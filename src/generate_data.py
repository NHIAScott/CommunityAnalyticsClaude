"""Generate synthetic NHIA community health data for the analytics dashboard."""

import csv
import os
import random
from datetime import date, timedelta

REGIONS = [
    "Greater Accra", "Ashanti", "Western", "Eastern", "Central",
    "Northern", "Upper East", "Upper West", "Volta", "Bono",
    "Bono East", "Ahafo", "Western North", "Oti", "Savannah", "North East",
]

DISTRICTS = {
    "Greater Accra": ["Accra Metropolitan", "Tema Metropolitan", "Ga East", "Ga West", "La Dade Kotopon"],
    "Ashanti": ["Kumasi Metropolitan", "Obuasi Municipal", "Ejisu", "Asante Akim North", "Mampong Municipal"],
    "Western": ["Sekondi-Takoradi Metro", "Ahanta West", "Tarkwa-Nsuaem", "Prestea-Huni Valley", "Ellembelle"],
    "Eastern": ["New Juaben South", "Birim Central", "Kwahu South", "Abuakwa South", "Suhum"],
    "Central": ["Cape Coast Metropolitan", "Mfantsiman", "Komenda-Edina", "Agona West", "Assin Central"],
    "Northern": ["Tamale Metropolitan", "Sagnarigu", "Yendi Municipal", "Tolon", "Savelugu"],
    "Upper East": ["Bolgatanga Municipal", "Bawku Municipal", "Kassena Nankana West", "Builsa North", "Talensi"],
    "Upper West": ["Wa Municipal", "Lawra", "Jirapa", "Nandom", "Sissala East"],
    "Volta": ["Ho Municipal", "Keta Municipal", "Ketu South", "South Tongu", "Hohoe Municipal"],
    "Bono": ["Sunyani Municipal", "Berekum East", "Dormaa Central", "Jaman South", "Tain"],
    "Bono East": ["Techiman Municipal", "Nkoranza South", "Atebubu-Amantin", "Kintampo North", "Sene West"],
    "Ahafo": ["Tano South", "Tano North", "Asunafo North", "Asunafo South", "Asutifi North"],
    "Western North": ["Sefwi Wiawso", "Bibiani Anwiaso Bekwai", "Juaboso", "Bodi", "Bia West"],
    "Oti": ["Kadjebi", "Krachi East", "Krachi West", "Nkwanta South", "Nkwanta North"],
    "Savannah": ["Damongo", "Bole", "Sawla-Tuna-Kalba", "West Gonja", "North Gonja"],
    "North East": ["Nalerigu", "Bunkpurugu-Nakpanduri", "Mamprugu Moagduri", "East Mamprusi", "Chereponi"],
}

FACILITY_TYPES = ["Hospital", "Health Centre", "CHPS Compound", "Clinic", "Polyclinic"]
CLAIM_TYPES = ["OPD", "IPD", "Maternity", "Emergency", "Specialist"]
DIAGNOSIS_CATEGORIES = [
    "Malaria", "Respiratory Infections", "Diarrhoeal Diseases",
    "Hypertension", "Diabetes", "Skin Diseases", "Anaemia",
    "Pregnancy-related", "Injuries/Trauma", "Eye Diseases",
]
AGE_GROUPS = ["0-4", "5-14", "15-24", "25-34", "35-44", "45-54", "55-64", "65+"]
GENDERS = ["Male", "Female"]


def generate_enrollment_data(output_path: str, start_date: date, months: int = 24):
    """Generate monthly enrollment data by region and district."""
    rows = []
    current = start_date
    for _ in range(months):
        for region, districts in DISTRICTS.items():
            for district in districts:
                base_pop = random.randint(20000, 250000)
                enrolled = int(base_pop * random.uniform(0.30, 0.75))
                active = int(enrolled * random.uniform(0.70, 0.95))
                new_reg = random.randint(50, 800)
                renewed = random.randint(100, 1500)
                expired = random.randint(30, 600)
                rows.append({
                    "date": current.strftime("%Y-%m-%d"),
                    "year": current.year,
                    "month": current.month,
                    "region": region,
                    "district": district,
                    "population_estimate": base_pop,
                    "total_enrolled": enrolled,
                    "active_members": active,
                    "new_registrations": new_reg,
                    "renewals": renewed,
                    "expired_memberships": expired,
                    "coverage_rate": round(enrolled / base_pop * 100, 1),
                })
        current = (current.replace(day=1) + timedelta(days=32)).replace(day=1)

    with open(output_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f"  Enrollment data: {len(rows)} rows -> {output_path}")


def generate_claims_data(output_path: str, start_date: date, months: int = 24):
    """Generate monthly claims data by region, facility type, and claim type."""
    rows = []
    current = start_date
    for _ in range(months):
        for region in REGIONS:
            for facility in FACILITY_TYPES:
                for claim_type in CLAIM_TYPES:
                    claims_submitted = random.randint(50, 5000)
                    claims_approved = int(claims_submitted * random.uniform(0.60, 0.95))
                    claims_rejected = claims_submitted - claims_approved
                    avg_cost = random.uniform(15.0, 500.0)
                    total_cost = round(claims_approved * avg_cost, 2)
                    avg_processing_days = round(random.uniform(5, 90), 1)
                    rows.append({
                        "date": current.strftime("%Y-%m-%d"),
                        "year": current.year,
                        "month": current.month,
                        "region": region,
                        "facility_type": facility,
                        "claim_type": claim_type,
                        "claims_submitted": claims_submitted,
                        "claims_approved": claims_approved,
                        "claims_rejected": claims_rejected,
                        "approval_rate": round(claims_approved / claims_submitted * 100, 1),
                        "total_amount_ghc": total_cost,
                        "avg_claim_cost_ghc": round(avg_cost, 2),
                        "avg_processing_days": avg_processing_days,
                    })
        current = (current.replace(day=1) + timedelta(days=32)).replace(day=1)

    with open(output_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f"  Claims data: {len(rows)} rows -> {output_path}")


def generate_utilization_data(output_path: str, start_date: date, months: int = 24):
    """Generate monthly health service utilization data."""
    rows = []
    current = start_date
    for _ in range(months):
        for region in REGIONS:
            for diagnosis in DIAGNOSIS_CATEGORIES:
                for age_group in AGE_GROUPS:
                    for gender in GENDERS:
                        visits = random.randint(10, 3000)
                        unique_patients = int(visits * random.uniform(0.5, 0.95))
                        repeat_visits = visits - unique_patients
                        referrals = random.randint(0, int(visits * 0.15))
                        rows.append({
                            "date": current.strftime("%Y-%m-%d"),
                            "year": current.year,
                            "month": current.month,
                            "region": region,
                            "diagnosis_category": diagnosis,
                            "age_group": age_group,
                            "gender": gender,
                            "total_visits": visits,
                            "unique_patients": unique_patients,
                            "repeat_visits": repeat_visits,
                            "referrals": referrals,
                        })
        current = (current.replace(day=1) + timedelta(days=32)).replace(day=1)

    with open(output_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f"  Utilization data: {len(rows)} rows -> {output_path}")


def generate_facility_data(output_path: str):
    """Generate facility master data."""
    rows = []
    fid = 1000
    for region, districts in DISTRICTS.items():
        for district in districts:
            n_facilities = random.randint(3, 12)
            for _ in range(n_facilities):
                ftype = random.choice(FACILITY_TYPES)
                rows.append({
                    "facility_id": f"FAC-{fid}",
                    "facility_name": f"{district} {ftype} {fid}",
                    "facility_type": ftype,
                    "region": region,
                    "district": district,
                    "beds": random.randint(0, 200) if ftype in ("Hospital", "Polyclinic") else 0,
                    "staff_count": random.randint(5, 300),
                    "nhia_credentialed": random.choice(["Yes", "Yes", "Yes", "No"]),
                    "latitude": round(random.uniform(4.7, 11.1), 4),
                    "longitude": round(random.uniform(-3.3, 1.2), 4),
                })
                fid += 1

    with open(output_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f"  Facility data: {len(rows)} rows -> {output_path}")


if __name__ == "__main__":
    random.seed(42)
    data_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
    os.makedirs(data_dir, exist_ok=True)

    start = date(2024, 1, 1)
    print("Generating NHIA synthetic data...")
    generate_enrollment_data(os.path.join(data_dir, "enrollment.csv"), start)
    generate_claims_data(os.path.join(data_dir, "claims.csv"), start)
    generate_utilization_data(os.path.join(data_dir, "utilization.csv"), start)
    generate_facility_data(os.path.join(data_dir, "facilities.csv"))
    print("Done!")
