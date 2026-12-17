CREATE ROLE soc_tier1 NOLOGIN;
CREATE ROLE soc_tier2 NOLOGIN;
CREATE ROLE soc_tier3_manager NOLOGIN;
CREATE ROLE sensor_ingest NOLOGIN;

REVOKE USAGE ON SCHEMA public FROM PUBLIC;
GRANT USAGE ON SCHEMA public TO soc_tier1, soc_tier2, soc_tier3_manager, sensor_ingest;

GRANT SELECT ON ALL TABLES IN SCHEMA public TO soc_tier1;
GRANT INSERT, UPDATE ON public.incident TO soc_tier1;
GRANT UPDATE (incident_id) ON public.alert TO soc_tier1;
GRANT USAGE, SELECT ON SEQUENCE public.incident_id_seq TO soc_tier1;

GRANT soc_tier1 TO soc_tier2;
GRANT INSERT, UPDATE ON public.vulnerability, public.asset_vulnerability TO soc_tier2;

GRANT soc_tier2 TO soc_tier3_manager;
GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA public TO soc_tier3_manager;
GRANT USAGE, SELECT ON ALL SEQUENCES IN SCHEMA public TO soc_tier3_manager;

GRANT INSERT ON public.alert TO sensor_ingest;
GRANT USAGE, SELECT ON SEQUENCE public.alert_id_seq TO sensor_ingest;
REVOKE SELECT, UPDATE, DELETE ON ALL TABLES IN SCHEMA public FROM sensor_ingest;
GRANT SELECT ON public.asset TO sensor_ingest;
