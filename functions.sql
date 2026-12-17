-- Funkcje w schemacie public (na podstawie soc.dump)

-- I. Liczba otwartych podatności CVE przypisanych do zasobu
CREATE OR REPLACE FUNCTION public.count_open_vulns(p_asset_id integer) RETURNS integer
    LANGUAGE plpgsql
AS $$
DECLARE
    v_count INT;
BEGIN
    SELECT COUNT(*) INTO v_count
    FROM public.asset_vulnerability
    WHERE asset_id = p_asset_id AND status = 'open';
    RETURN v_count;
END;
$$;

COMMENT ON FUNCTION public.count_open_vulns(p_asset_id integer) IS 'Zwraca liczbę otwartych podatności CVE przypisanych do danego zasobu';


-- II. Aktywne incydenty analityka wraz z liczbą podpiętych alertów
CREATE OR REPLACE FUNCTION public.get_analyst_open_incidents(p_analyst_id integer)
    RETURNS TABLE(
        incident_id integer,
        title character varying,
        severity public.severity_level,
        status public.incident_status,
        opened_at timestamp with time zone,
        alert_count bigint
    )
    LANGUAGE plpgsql
AS $$
BEGIN
    RETURN QUERY
    SELECT
        i.id,
        i.title,
        i.severity,
        i.status,
        i.opened_at,
        COUNT(a.id)
    FROM public.incident i
    LEFT JOIN public.alert a ON a.incident_id = i.id
    WHERE i.analyst_id = p_analyst_id
      AND i.status IN ('new', 'in_progress')
    GROUP BY i.id, i.title, i.severity, i.status, i.opened_at
    ORDER BY i.severity DESC, i.opened_at ASC;
END;
$$;

COMMENT ON FUNCTION public.get_analyst_open_incidents(p_analyst_id integer) IS 'Zwraca tabelę aktywnych incydentów (new / in_progress) przypisanych do analityka wraz z liczbą alertów';


-- III. Podpięcie alertu pod otwarty incydent z wpisem do incident.timeline
CREATE OR REPLACE FUNCTION public.assign_alert_to_incident(p_alert_id bigint, p_incident_id integer)
    RETURNS void
    LANGUAGE plpgsql
AS $$
DECLARE
    v_status public.incident_status;
BEGIN
    SELECT status INTO v_status
    FROM public.incident
    WHERE id = p_incident_id;

    IF NOT FOUND THEN
        RAISE EXCEPTION 'Incydent o id % nie istnieje', p_incident_id;
    END IF;

    IF v_status = 'closed' THEN
        RAISE EXCEPTION 'Nie mozna podpiac alertu pod zamkniety incydent (id %)', p_incident_id;
    END IF;

    UPDATE public.alert
    SET incident_id = p_incident_id
    WHERE id = p_alert_id;

    IF NOT FOUND THEN
        RAISE EXCEPTION 'Alert o id % nie istnieje', p_alert_id;
    END IF;

    UPDATE public.incident
    SET timeline = timeline || jsonb_build_object(
        'timestamp', CURRENT_TIMESTAMP,
        'event', 'alert_assigned',
        'alert_id', p_alert_id,
        'by', CURRENT_USER
    )
    WHERE id = p_incident_id;
END;
$$;

COMMENT ON FUNCTION public.assign_alert_to_incident(p_alert_id bigint, p_incident_id integer) IS 'Podpina alert pod otwarty incydent i dopisuje zdarzenie do incident.timeline';
