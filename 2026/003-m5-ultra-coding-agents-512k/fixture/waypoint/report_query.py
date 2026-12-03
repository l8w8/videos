def list_reports(connection, tenant, state):
    return connection.execute(
        "SELECT name FROM reports WHERE tenant = ? AND state LIKE ? ORDER BY name",
        (tenant, state),
    ).fetchall()
