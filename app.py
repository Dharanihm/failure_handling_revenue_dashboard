from flask import Flask, render_template
import pandas as pd
import os


app = Flask(__name__)


DATA_PATH = "data/revenue_data.csv"


def load_data():

    try:
        df = pd.read_csv(DATA_PATH)

        df["date"] = pd.to_datetime(df["date"])

        return df

    except Exception as e:

        print("Data loading failed:", e)

        return pd.DataFrame(
            columns=[
                "user_id",
                "date",
                "revenue",
                "cohort"
            ]
        )



@app.route("/")

def dashboard():

    df = load_data()


    if df.empty:

        return render_template(
            "index.html",
            error="No revenue data available"
        )


    # Total Revenue

    total_revenue = df["revenue"].sum()



    # Users

    total_users = df["user_id"].nunique()



    # ARPU

    arpu = round(
        total_revenue / total_users,
        2
    )



    # Cohort Revenue

    cohort_revenue = (
        df.groupby("cohort")
        ["revenue"]
        .sum()
        .reset_index()
    )


    cohorts = cohort_revenue["cohort"].tolist()

    revenues = cohort_revenue["revenue"].tolist()



    return render_template(
        "index.html",

        revenue=total_revenue,

        users=total_users,

        arpu=arpu,

        cohorts=cohorts,

        revenues=revenues
    )



@app.errorhandler(500)

def server_error(error):

    return render_template(

        "index.html",

        error="Server error occurred"

    ),500



if __name__=="__main__":

    app.run(
        host="0.0.0.0",
        port=5000
    ) 