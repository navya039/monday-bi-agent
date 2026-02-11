import pandas as pd
DEALS_BOARD_ID = 5026564164
WORK_BOARD_ID = 5026564289

def convert_to_dataframe(board_response):

    items = board_response["data"]["boards"][0]["items_page"]["items"]
    rows = []

    for item in items:
        row_data = {"Item Name": item["name"]}

        for col in item["column_values"]:
            column_title = col["column"]["title"]
            row_data[column_title] = col["text"]

        rows.append(row_data)

    df = pd.DataFrame(rows)

    return df


def clean_deals_data(df):

    # Clean revenue column
    if "Masked Deal value" in df.columns:
        df["Masked Deal value"] = (
            df["Masked Deal value"]
            .str.replace(",", "", regex=False)
            .str.replace("₹", "", regex=False)
        )
        df["Masked Deal value"] = pd.to_numeric(df["Masked Deal value"], errors="coerce")

    # Convert dates
    date_columns = [
        "Close Date (A)",
        "Tentative Close Date",
        "Created Date"
    ]

    for col in date_columns:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")

    # Convert probability to numeric
    if "Closure Probability" in df.columns:
        probability_map = {
            "High": 0.9,
            "Medium": 0.6,
            "Low": 0.3
        }
        df["Probability Numeric"] = df["Closure Probability"].map(probability_map)

    return df


def clean_work_orders_data(df):

    numeric_columns = [
        "Amount in Rupees (Excl of GST) (Masked)",
        "Billed Value in Rupees (Excl of GST.) (Masked)",
        "Collected Amount in Rupees (Incl of GST.) (Masked)",
        "Amount Receivable (Masked)"
    ]

    for col in numeric_columns:
        if col in df.columns:
            df[col] = (
                df[col]
                .str.replace(",", "", regex=False)
                .str.replace("₹", "", regex=False)
            )
            df[col] = pd.to_numeric(df[col], errors="coerce")

    date_columns = [
        "Data Delivery Date",
        "Collection Date",
        "Last invoice date"
    ]

    for col in date_columns:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")

    return df
