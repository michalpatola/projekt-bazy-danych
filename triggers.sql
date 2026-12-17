-- Triggery i funkcje wyzwalające w schemacie public (na podstawie soc.dump)

-- I. incident_initial_timeline_trg: wpis otwierający historię nowego incydentu
CREATE OR REPLACE FUNCTION public.incident_initial_timeline_fn() RETURNS trigger
    LANGUAGE plpgsql
AS $$
BEGIN
    IF NEW.timeline = '[]'::jsonb THEN
        NEW.timeline := jsonb_build_array(
            jsonb_build_object(
                'event', 'incident_opened',
                'timestamp', CURRENT_TIMESTAMP,
                'by', CURRENT_USER
            )
        );
    END IF;

    RETURN NEW;
END;
$$;

CREATE OR REPLACE TRIGGER incident_initial_timeline_trg
    BEFORE INSERT ON public.incident
    FOR EACH ROW
    EXECUTE FUNCTION public.incident_initial_timeline_fn();


-- II. incident_status_change_trg: resolved_at i wpis 'status_changed' przy zmianie statusu
CREATE OR REPLACE FUNCTION public.incident_status_change_fn() RETURNS trigger
    LANGUAGE plpgsql
AS $$
BEGIN
    -- Ustawienie lub wyczyszczenie resolved_at zależnie od nowego statusu
    IF NEW.status IN ('resolved', 'closed') THEN
        IF NEW.resolved_at IS NULL THEN
            NEW.resolved_at := CURRENT_TIMESTAMP;
        END IF;
    ELSIF NEW.status IN ('new', 'in_progress') THEN
        NEW.resolved_at := NULL;
    END IF;

    -- Dopisanie wpisu audytowego na koniec tablicy JSONB w kolumnie timeline
    NEW.timeline := NEW.timeline || jsonb_build_array(
        jsonb_build_object(
            'event', 'status_changed',
            'timestamp', CURRENT_TIMESTAMP,
            'by', CURRENT_USER,
            'old_status', OLD.status,
            'new_status', NEW.status
        )
    );

    -- Zwrócenie zmodyfikowanego wiersza do zapisu
    RETURN NEW;
END;
$$;

CREATE OR REPLACE TRIGGER incident_status_change_trg
    BEFORE UPDATE OF status ON public.incident
    FOR EACH ROW
    WHEN (OLD.status IS DISTINCT FROM NEW.status)
    EXECUTE FUNCTION public.incident_status_change_fn();


-- III. asset_vuln_patched_trg: spójność kolumn status i patched_at
CREATE OR REPLACE FUNCTION public.asset_vuln_patched_fn() RETURNS trigger
    LANGUAGE plpgsql
AS $$
BEGIN
    IF NEW.status = 'patched' THEN
        IF NEW.patched_at IS NULL THEN
            NEW.patched_at := CURRENT_TIMESTAMP;
        END IF;
    ELSE
        NEW.patched_at := NULL;
    END IF;

    RETURN NEW;
END;
$$;

CREATE OR REPLACE TRIGGER asset_vuln_patched_trg
    BEFORE INSERT OR UPDATE ON public.asset_vulnerability
    FOR EACH ROW
    EXECUTE FUNCTION public.asset_vuln_patched_fn();


-- IV. alert_escalate_incident_severity_trg: eskalacja severity incydentu przez alert
CREATE OR REPLACE FUNCTION public.alert_escalate_incident_severity_fn() RETURNS trigger
    LANGUAGE plpgsql
AS $$
BEGIN
    UPDATE public.incident
    SET severity = NEW.severity,
        timeline = timeline || jsonb_build_array(
            jsonb_build_object(
                'event', 'severity_escalated',
                'timestamp', CURRENT_TIMESTAMP,
                'by', CURRENT_USER,
                'alert_id', NEW.id,
                'old_severity', severity,
                'new_severity', NEW.severity
            )
        )
    WHERE id = NEW.incident_id
      AND severity < NEW.severity;

    RETURN NEW;
END;
$$;

CREATE OR REPLACE TRIGGER alert_escalate_incident_severity_trg
    AFTER INSERT OR UPDATE OF incident_id ON public.alert
    FOR EACH ROW
    WHEN (NEW.incident_id IS NOT NULL)
    EXECUTE FUNCTION public.alert_escalate_incident_severity_fn();
