"""Shared names for the airline disruption demo.

Edit CATALOG and SCHEMA to match your workspace.
Every notebook imports table names from here, so no notebook
depends on variables defined in another notebook.
"""
# catalog = "airline_disruption"
# schema = "dev"
# table_prefix = "v02"

# from databricks.sdk.runtime import dbutils

# catalog = dbutils.widgets.get("catalog")
# schema = dbutils.widgets.get("schema")
# table_prefix = dbutils.widgets.get("table_prefix")



def get_table_names(dbutils):

    catalog = dbutils.widgets.get("catalog")
    schema = dbutils.widgets.get("schema")
    table_prefix = dbutils.widgets.get("table_prefix")

    def _table(name):
        return f"{catalog}.{schema}.{table_prefix}_{name}"

    return {
        # Bronze
        "bronze_table": _table("bronze_assignment_events"),
        "bronze_cancellations_table": _table("bronze_cancellations"),
        "bronze_refunds_table": _table("bronze_refunds"),

        # Silver
        "history_table": _table("silver_assignment_history"),
        "current_table": _table("silver_assignment_current"),
        "intervals_table": _table("silver_assignment_intervals"),
        "cancellations_table": _table("silver_cancellations"),
        "refund_current_table": _table("silver_refund_current"),

        # Gold
        "affected_table": _table("gold_affected_segments"),
        "rebooked_table": _table("gold_rebooking_outcomes"),
        "cases_table": _table("gold_disruption_cases"),
        "refund_total_table": _table("gold_refund_total"),
    }

# def get_table_names(catalog, schema, table_prefix):

#     def _table(name):
#         return f"{catalog}.{schema}.{table_prefix}_{name}"

#     return {
#         # Bronze
#         "bronze_table": _table("bronze_assignment_events"),
#         "bronze_cancellations_table": _table("bronze_cancellations"),
#         "bronze_refunds_table": _table("bronze_refunds"),

#         # Silver
#         "history_table": _table("silver_assignment_history"),
#         "current_table": _table("silver_assignment_current"),
#         "intervals_table": _table("silver_assignment_intervals"),
#         "cancellations_table": _table("silver_cancellations"),
#         "refund_current_table": _table("silver_refund_current"),

#         # Gold
#         "affected_table": _table("gold_affected_segments"),
#         "rebooked_table": _table("gold_rebooking_outcomes"),
#         "cases_table": _table("gold_disruption_cases"),
#         "refund_total_table": _table("gold_refund_total"),
#     }