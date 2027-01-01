from lib.DataReader import read_customers, read_orders
from lib.DataManipulation import (
    count_orders_state,
    filter_closed_orders,
    join_orders_customers,
)
from lib.ConfigReader import get_app_config


def test_state_aggregate_matches_reference_file(spark):
    orders_df = read_orders(spark, "LOCAL")
    customers_df = read_customers(spark, "LOCAL")
    joined_df = join_orders_customers(
        filter_closed_orders(orders_df),
        customers_df,
    )
    state_aggregate = count_orders_state(joined_df)
    expected_aggregate = (
        spark.read.option("header", "true")
        .schema("state string, count long")
        .csv("data/state_aggregate.csv")
    )

    actual_rows = state_aggregate.orderBy("state").collect()
    expected_rows = expected_aggregate.orderBy("state").collect()
    assert actual_rows == expected_rows


def test_read_customer_data(spark):
    customers_df = read_customers(spark, "LOCAL")
    customers_count = customers_df.count()
    assert customers_count == 12435

def test_read_orders_data(spark):
    orders_df = read_orders(spark, "LOCAL")
    orders_count = orders_df.count()
    assert orders_count == 68884

def test_filter_closed_orders(spark):
    orders_df = read_orders(spark, "LOCAL")
    closed_orders_df = filter_closed_orders(orders_df)
    closed_orders_count = closed_orders_df.count()
    assert closed_orders_count == 7556  # Replace with the actual expected count of closed orders

def test_read_app_config(spark):
    config = get_app_config("LOCAL")
    assert config["orders.file.path"] == "data/orders.csv"  # Replace with the actual path if different
    assert config["customers.file.path"] == "data/customers.csv"  # Replace with the actual path if different