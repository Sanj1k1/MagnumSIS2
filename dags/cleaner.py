import pandas as pd

def clean_data(input_path: str, output_path: str):
    """
    Clean and preprocess scraped product data.
    """

    # Load data
    df = pd.read_csv(input_path)

    # 1. Detect missing values
    print("Missing values before cleaning:")
    print(df.isna().sum())

    # Normalize empty name values
    df["name"] = df["name"].replace(" ", pd.NA)

    # Drop rows where name, old_price, price are all None
    df.dropna(subset=["name", "old_price", "price"], how="all", inplace=True)

    # Remove duplicates
    df = df.drop_duplicates(keep="first")

    # Replace "Социальная цена" with None
    df["old_price"] = df["old_price"].replace("Социальная цена", pd.NA)

    # Remove " тг" from price fields
    df['price'] = df['price'].str.replace(" тг", "", regex=False).str.replace(" ", "", regex=False).str.replace(",", "", regex=False)
    df['old_price'] = df['old_price'].str.replace(" тг", "", regex=False).str.replace(" ", "", regex=False).str.replace(",", "", regex=False)

    df = df[df['price'].notna()]
    
    # Convert prices to integers (fill missing old_price with mean)
    df['price'] = pd.to_numeric(df['price'], errors='coerce')
    df['old_price'] = pd.to_numeric(df['old_price'], errors='coerce')

    old_price_mean = df["old_price"].dropna().astype(int).mean()
    df["old_price"] = df["old_price"].fillna(old_price_mean).astype(int)

    df['price'] = df['price'].astype(int)
    df['old_price'] = df['old_price'].astype(int)
    
    # Save cleaned version
    df.to_csv(output_path, index=False)

    print("Cleaning completed. Saved:", output_path)
    return df


if __name__ == "__main__":
    clean_data("../data/raw.csv", "../data/clean.csv")