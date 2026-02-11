def work_order_risks(work_df):

    risks = []

    # High receivables
    if "Amount Receivable (Masked)" in work_df.columns:
        high_ar = work_df[work_df["Amount Receivable (Masked)"] > 1000000]

        if len(high_ar) > 0:
            risks.append(
                f"{len(high_ar)} work orders have receivables greater than ₹10L."
            )

    # Billing status issues
    if "Billing Status" in work_df.columns:
        update_required = work_df[work_df["Billing Status"] == "Update Required"]

        if len(update_required) > 0:
            risks.append(
                f"{len(update_required)} projects marked as 'Update Required' in billing."
            )

    # Execution not started
    if "Execution Status" in work_df.columns:
        not_started = work_df[work_df["Execution Status"] == "Not Started"]

        if len(not_started) > 0:
            risks.append(
                f"{len(not_started)} projects not yet started."
            )

    return risks
