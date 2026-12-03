from .authorization import can_export
from .paths import report_location
from .report_query import list_reports


class ReportService:
    def __init__(self, root, connection):
        self.root = root
        self.connection = connection

    def list(self, identity, tenant, state):
        if not can_export(identity, tenant):
            raise PermissionError("export denied")
        return list_reports(self.connection, tenant, state)

    def read(self, identity, tenant, filename):
        if not can_export(identity, tenant):
            raise PermissionError("export denied")
        return report_location(self.root, tenant, filename).read_bytes()
