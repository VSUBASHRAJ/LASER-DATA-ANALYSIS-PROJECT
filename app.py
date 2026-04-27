import streamlit as st
import pandas as pd
import re

st.set_page_config(page_title="BOM vs CAD Analyzer", layout="wide")

st.title(" Client vs CAD Clean Extraction + MM,QT Validation")


bom_file = st.file_uploader(" Upload Client Excel Data", type=["xlsx"], key="bom")
cad_file = st.file_uploader(" Upload CAD_Output Excel Data", type=["xlsx"], key="cad")


# ---------------- BOM THK ---------------- #
def extract_thk_bom(desc):
    if pd.isna(desc):
        return "UNKNOWN"
    match = re.search(r"(\d+)\s*(THK|MM|mm)", str(desc))
    return match.group(1) + " MM" if match else "UNKNOWN"


# ---------------- CAD THK (FROM PART NAME) ---------------- #
def extract_thk_cad(text):
    if pd.isna(text):
        return "UNKNOWN"
    match = re.search(r"(\d+)(?=MM)", str(text))
    return match.group(1) + " MM" if match else "UNKNOWN"


# ---------------- CAD PART NUMBER FIX (IMPORTANT) ---------------- #
def extract_cad_part_number(text):
    if pd.isna(text):
        return ""

    text = str(text)

    # remove everything starting from -<number>MM
    match = re.match(r"^(.*?)-\d+MM", text)

    if match:
        return match.group(1)

    return text


# ---------------- CLEAN BOM ---------------- #
def process_bom(df):
    df.columns = df.columns.str.strip()

    df = df.rename(columns={
        "Item No": "Item_No",
        "Part Number": "Part_Number",
        "Description": "Description",
        "Qty": "Qty"
    })

    df["MM"] = df["Description"].apply(extract_thk_bom)

    return df[["Item_No", "Part_Number", "MM", "Qty"]]


# ---------------- CLEAN CAD ---------------- #
def process_cad(df):
    df.columns = df.columns.str.strip()

    df = df.rename(columns={
        "Part name": "Part_Name",
        "Amount:": "Qty"
    })

    #  FIXED PART NUMBER (NO MM INCLUDED)
    df["Part_Number"] = df["Part_Name"].apply(extract_cad_part_number)

    #  THK EXTRACTION
    df["MM"] = df["Part_Name"].apply(extract_thk_cad)

    return df[["Part_Name", "Part_Number", "MM", "Qty"]]


# ---------------- MAIN ---------------- #
if bom_file and cad_file:

    bom_raw = pd.read_excel(bom_file)
    cad_raw = pd.read_excel(cad_file)

    st.subheader(" Raw BOM")
    st.dataframe(bom_raw)

    st.subheader(" Raw CAD")
    st.dataframe(cad_raw)

    # ---------------- CLEAN ---------------- #
    bom = process_bom(bom_raw)
    cad = process_cad(cad_raw)

    st.subheader(" Clean BOM")
    st.dataframe(bom, use_container_width=True)

    st.subheader(" Clean CAD (FIXED PART NUMBER)")
    st.dataframe(cad, use_container_width=True)

    # ---------------- CAD DRIVEN MM ---------------- #
    cad_mm_list = sorted(cad["MM"].unique())
    st.success(f" CAD MM Groups: {cad_mm_list}")

    # ---------------- FILTER BOM BASED ON CAD MM ---------------- #
    bom_filtered = bom[bom["MM"].isin(cad_mm_list)]
    cad_filtered = cad[cad["MM"].isin(cad_mm_list)]

    # ---------------- FINAL COMPARISON ---------------- #
    comparison = pd.merge(
        bom_filtered,
        cad_filtered,
        on=["Part_Number", "MM"],
        how="outer",
        suffixes=("_BOM", "_CAD")
    )

    comparison["Qty_BOM"] = comparison["Qty_BOM"].fillna(0)
    comparison["Qty_CAD"] = comparison["Qty_CAD"].fillna(0)

    # ---------------- STATUS ---------------- #
    def status(row):
        if row["Qty_BOM"] == 0:
            return " MM Mismatch EXTRA IN CAD"
        elif row["Qty_CAD"] == 0:
            return " MISSING IN CAD"
        elif row["Qty_BOM"] == row["Qty_CAD"]:
            return " MATCH"
        else:
            return " QTY MISMATCH"

    comparison["Status"] = comparison.apply(status, axis=1)

    # ---------------- FINAL TABLE ---------------- #
    final_table = pd.DataFrame({
        "Item No": range(1, len(comparison) + 1),
        "Part Number": comparison["Part_Number"],
        "MM": comparison["MM"],
        "Quantity (BOM)": comparison["Qty_BOM"],
        "Quantity (CAD)": comparison["Qty_CAD"],
        "Status": comparison["Status"]
    })

    # ---------------- OUTPUT ---------------- #
    st.subheader(" Final Comparison Table")
    st.dataframe(final_table, use_container_width=True)

    # ---------------- SUMMARY ---------------- #
    st.subheader(" Summary")

    st.write(" Match:", len(final_table[final_table["Status"] == " MATCH"]))
    st.write(" Mismatch:", len(final_table[final_table["Status"] == " QTY MISMATCH"]))
    st.write(" Missing in CAD:", len(final_table[final_table["Status"] == " MISSING IN CAD"]))
    st.write(" Extra in CAD:", len(final_table[final_table["Status"] == " EXTRA IN CAD"]))

    # ---------------- DOWNLOAD ---------------- #
    output_file = "BOM_CAD_Final_Report.xlsx"
    final_table.to_excel(output_file, index=False)

    with open(output_file, "rb") as f:
        st.download_button(
            " Download Report",
            f,
            file_name=output_file
        )

else:
    st.info(" Upload both BOM and CAD Excel files")