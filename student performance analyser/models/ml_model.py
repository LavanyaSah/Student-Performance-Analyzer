def predict_performance(cursor):
    import pandas as pd
    from sklearn.linear_model import LinearRegression

    query = """
    SELECT roll_no, marks
    FROM marks
    """

    cursor.execute(query)
    data = cursor.fetchall()

    df = pd.DataFrame(data, columns=["roll_no", "marks"])
    df["roll_no"]=pd.to_numeric(df["roll_no"])
    df["marks"]=pd.to_numeric(df["marks"])

    # Prepare data
    X = df[["roll_no"]]
    y = df["marks"]

    # Train model
    model = LinearRegression()
    model.fit(X, y)

    # Predict for next roll number
    next_roll_value = df["roll_no"].max()+1
    next_roll_df=pd.DataFrame({"roll_no":[next_roll_value]})
    prediction = model.predict(next_roll_df)

    print("\nML Prediction:")
    print("Predicted marks for next student:", prediction[0])
