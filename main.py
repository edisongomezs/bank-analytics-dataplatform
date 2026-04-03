from src.data_generation.data_generator import generate_transactions
from src.data_quality.data_quality import validate_data
from src.modeling.data_model import build_star_schema
from src.transformation.business_metrics import generate_kpis

def main():
    print("Starting Data Platform Pipeline...")

    df = generate_transactions()

    clean_df = validate_data(df)

    fact_df = build_star_schema(clean_df)

    kpis = generate_kpis(fact_df)

    print("\nKPIs:")
    print(kpis)

if __name__ == "__main__":
    main()