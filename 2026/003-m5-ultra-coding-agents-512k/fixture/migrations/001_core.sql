CREATE TABLE merchant_events (
    tenant TEXT NOT NULL,
    id TEXT NOT NULL,
    captured_at TEXT NOT NULL,
    amount TEXT NOT NULL,
    PRIMARY KEY (tenant, id)
);

CREATE TABLE reports (
    tenant TEXT NOT NULL,
    state TEXT NOT NULL,
    name TEXT NOT NULL,
    PRIMARY KEY (tenant, name)
);

CREATE INDEX report_filters ON reports (tenant, state, name);
