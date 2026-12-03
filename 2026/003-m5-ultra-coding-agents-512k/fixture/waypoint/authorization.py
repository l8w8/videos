def can_export(identity, tenant):
    return identity.tenant == tenant or "exports:read" in identity.permissions
