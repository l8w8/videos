# Service contracts

The import boundary is the merchant event. Dispatch reserves a tenant-scoped
event ID for the duration of retries and records a durable receipt on success.
A provider error or cancellation should leave the event eligible for replay.
Backoff starts at the supplied base and saturates at the ceiling.

The settlement job converts captures to the merchant's effective IANA time zone
before grouping. Explicit offsets denote an instant. Merchant wall time can
cross DST transitions, so ambiguous and nonexistent values must be handled
before grouping. Currency values enter as strings and leave as fixed cents.

Integration delivery is configured per endpoint. The worker writes an entire
contiguous batch to the send adapter and uses monotonic time for pacing. Sleep
and send are dependency-injected so tests can freeze timing without waiting.

Plugin manifests are inert registration metadata. The loader does not import
or execute plugin code. In v2 the entry object contains a module and function.
Installation errors include the file and a field path for the console.

Catalog writes persist a revision and then invalidate its cached projection.
A database read can finish after a newer invalidation. Its caller owns the old
snapshot in that case, while future callers need a freshly cached revision.

Report access is tenant-scoped. A report state filter is an exact enumerated
value. The console maps missing or invalid filters to its existing error code.
