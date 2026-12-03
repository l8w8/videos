def handle_list(service, identity, tenant, query):
    try:
        return 200, {"reports": service.list(identity, tenant, query["state"])}
    except PermissionError:
        return 403, {"error": "export_denied"}
    except (KeyError, ValueError):
        return 400, {"error": "invalid_filter"}
