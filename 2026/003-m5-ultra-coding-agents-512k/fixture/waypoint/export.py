import csv
import io


def export_csv(totals):
    output = io.StringIO(newline="")
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(["tenant", "local_day", "amount"])
    for (tenant, day), amount in totals.items():
        writer.writerow([tenant, day.isoformat(), str(amount)])
    return output.getvalue()
