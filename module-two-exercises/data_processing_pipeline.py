import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path

#A reusable data processing pipeline
class DataPipeline:

    def __init__(self, filepath):
        self.filepath = filepath

        try:
            self.df = pd.read_csv(filepath)
            print("File loaded successfully.")
        except Exception as e:
            print(f"Error loading file: {e}")
            self.df = pd.DataFrame()
#Clean data
    def clean(self):
        #Remove duplicate employee id's
        self.df = self.df.drop_duplicates(
            subset="employee_id"
        )
        #Stanadardize names
        self.df["name"] = (
            self.df["name"]
            .str.strip()
            .str.title()
        )
        #Department mapping
        department_map = {
            "eng": "Engineering",
            "engineering": "Engineering",

            "mktg": "Marketing",
            "marketing": "Marketing",

            "fin": "Finance",
            "finance": "Finance",

            "hr": "Human Resources",
            "h.r.": "Human Resources",
            "human resources": "Human Resources",

            "sales": "Sales"
        }

        self.df["department"] = (
            self.df["department"]
            .str.strip()
            .str.lower()
            .replace(department_map)
        )

        office_map = {
            "new york": "New York",
            "nyc": "New York",

            "seattle": "Seattle",
            "sea": "Seattle",

            "chicago": "Chicago",
            "chi": "Chicago",

            "austin": "Austin",
            "austin, tx": "Austin",
            "atx": "Austin",

            "remote": "Remote",
            "work from home": "Remote"
        }

        self.df["office_location"] =(
            self.df["office_location"]
            .str.strip()
            .str.lower()
            .replace(office_map)
        )

        self.df["salary"] = (
        self.df["salary"]
        .astype(str)
        .str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False)
        )
        self.df["salary"] = pd.to_numeric(
            self.df["salary"],
            errors="coerce"
        )

        self.df["survey_date"] = pd.to_datetime(
            self.df["survey_date"],
            errors="coerce"

        )

        self.df["salary"] = self.df["salary"].fillna(
            self.df["salary"].median()
        )

        self.df["years_experience"] = (
            self.df["years_experience"]
            .fillna(
                self.df["years_experience"].median()
            )
        )

        self.df["satisfaction_score"] = (
            self.df["satisfaction_score"]
            .fillna(
                self.df["satisfaction_score"].median()

            )
        )

        self.df["comments"] =(
            self.df["comments"]
            .fillna("No Comment")
        )

        self.df.loc[
            self.df["salary"] < 0,
            "salary"
        ] = pd.NA

        self.df["salary"] = self.df["salary"].fillna(
            self.df["salary"].median()
        )

        self.df.loc[
            self.df["years_experience"] > 50,
            "years_experience"
        ] = pd.NA

        self.df["years_experience"] =(
            self.df["years_experience"]
            .fillna(
                self.df["years_experience"].median
            )
        )

        self.df.loc[
            (self.df["satisfaction_score"] < 1) |
            (self.df["satisfaction_score"] > 10),
            "satisfaction_score"
        ] = pd.NA

        self.df["satisfaction_score"] =(
            self.df["satisfaction_score"]
            .fillna(
                self.df["satisfaction_score"].median()
            )
        )

        original_rows = len(self.df)

        self.df = self.df.drop_duplicates(
            subset="employee_id"
        )

        duplicates_removed = original_rows - len(self.df)

        print("\n=== Cleaning Summary ===")
        print(f"Duplicates removed: {duplicates_removed}")
        print("Missing values handled.")
        print("Invalid values corrected.")

        return self


#Analyze data
    def analyze(self):

        avg_salary_by_department = (
            self.df.groupby("department")["salary"]
            .mean()
        )

        print("\nAverage Salary by Department:")
        print(avg_salary_by_department)

        

        avg_satisfaction_by_department = (
            self.df.groupby("department")["satisfaction_score"]
            .mean()
        )

        print("\nAverage Satisfaction by Department:")
        print(avg_satisfaction_by_department)



        headcount_by_location = (
            self.df["office_location"]
            .value_counts()
        )

        print("\nHeadcount by Office Location:")
        print(headcount_by_location)


        correlation = self.df["years_experience"].corr(
            self.df["salary"]
        )

        print("\nCorrelation Between Experience and Salary:")
        print(correlation)


        highest_paying_department = (
            self.df.groupby("department")["salary"]
            .mean()
            .idxmax()
        )

        print("\nHighest Paying Department")
        print(highest_paying_department)

    def visualize(self):

        plt.figure(figsize=(12, 5))

        #Chart 1 aveage salary by dept
        plt.subplot(1, 2, 1)

        self.df.groupby("department")["salary"].mean().plot(
            kind="bar"
        )

        plt.title("Average Salary by Department")
        plt.ylabel("Salary")

        #Chart 2 salary distribtion
        plt.subplot(1, 2, 2)

        self.df["salary"].plot(
           kind="hist",
           bins=10
        )

        plt.title("Salary Distribution")
        plt.xlabel("Salary")

        plt.tight_layout()

        plt.savefig("charts.png")

        print("Charts saved succesfully.")

    def export(self):

        self.df.to_csv(
            "clean_data.csv",
            index=False
        )

        print("Clean data exported successfully.")

    def run(self):
        self.clean()
        results = self.analyze()
        self.visualize()
        self.export()

        return results

pipeline = DataPipeline(
    "python/pre-work-videos/data/messy_employee_survey.csv"
)

pipeline.run()

       










