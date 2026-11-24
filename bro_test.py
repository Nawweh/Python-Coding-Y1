import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
FILE_PATH = Path(__file__).parent
CSV_PATH = (FILE_PATH/"TaskBro.csv")

def testing_stuffs():
    df = pd.read_csv(CSV_PATH)

    df1=df.loc[df["Venue"] == "Arena A"]
    df1 = df1.groupby("Venue")["Attendence"].mean()
    df1.reset_index()

    df2=df.loc[df["Venue"] == "Arena B"]
    df2 = df2.groupby("Venue")["Attendence"].mean()
    df2.reset_index()

    plt.figure()
    df1.plot(kind = "barh", x="Venue", xlabel="the first one", y="Attendance", color="r", figsize=(10,8), label="bro")
    df2.plot(kind = "barh", x="Venue", xlabel="the other one",  y="Attendance", color="g", figsize=(10,8), label="bro2")

    plt.legend()

    plt.show()

testing_stuffs()