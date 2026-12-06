
from flask import Flask, render_template, request, redirect, url_for, flash
from db import connect_db
from decimal import Decimal, InvalidOperation
from datetime import date

app = Flask(__name__)
app.secret_key = "expense_tracker_secret_key"


@app.route("/")
def home():
    con = connect_db()
    transactions = []
    total_income = Decimal("0.00")
    total_expenses = Decimal("0.00")

    if con:
        cursor = con.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM transactions ORDER BY date DESC, id DESC")
            transactions = cursor.fetchall()

            for t in transactions:
                amount = Decimal(str(t["amount"]))
                if t["type"] == "Income":
                    total_income += amount
                else:
                    total_expenses += amount

        except Exception as e:
            print("Error:", e)
            flash("Unable to load transactions.", "error")
        finally:
            cursor.close()
            con.close()

    balance = total_income - total_expenses

    return render_template(
        "index.html",
        transactions=transactions,
        total_income=total_income,
        total_expenses=total_expenses,
        balance=balance,
        today=date.today().isoformat()
    )


@app.route("/add", methods=["POST"])
def add_transaction():
    title = request.form.get("title", "").strip()
    amount = request.form.get("amount", "").strip()
    transaction_type = request.form.get("type", "")
    category = request.form.get("category", "")
    transaction_date = request.form.get("date", "")

    if not title or not category or transaction_type not in ["Income", "Expense"]:
        flash("Please fill all fields correctly.", "error")
        return redirect(url_for("home"))

    try:
        amount = Decimal(amount)
        if not amount.is_finite() or amount <= 0:
            raise InvalidOperation
    except (InvalidOperation, ValueError):
        flash("Enter a valid positive amount.", "error")
        return redirect(url_for("home"))

    try:
        date.fromisoformat(transaction_date)
    except (ValueError, TypeError):
        flash("Enter a valid date.", "error")
        return redirect(url_for("home"))

    con = connect_db()

    if con:
        cursor = con.cursor()
        try:
            cursor.execute(
                """INSERT INTO transactions
                (title, amount, type, category, date)
                VALUES (%s, %s, %s, %s, %s)""",
                (title, amount, transaction_type, category, transaction_date)
            )
            con.commit()
            flash("Transaction added successfully!", "success")

        except Exception as e:
            con.rollback()
            print("Error:", e)
            flash("Unable to add transaction.", "error")

        finally:
            cursor.close()
            con.close()
    else:
        flash("Database connection failed.", "error")

    return redirect(url_for("home"))


@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_transaction(id):
    con = connect_db()

    if not con:
        flash("Database connection failed.", "error")
        return redirect(url_for("home"))

    cursor = con.cursor(dictionary=True)

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        amount = request.form.get("amount", "").strip()
        transaction_type = request.form.get("type", "")
        category = request.form.get("category", "")
        transaction_date = request.form.get("date", "")

        if not title or not category or transaction_type not in ["Income", "Expense"]:
            flash("Please fill all fields correctly.", "error")
            cursor.close()
            con.close()
            return redirect(url_for("edit_transaction", id=id))

        try:
            amount = Decimal(amount)
            if not amount.is_finite() or amount <= 0:
                raise InvalidOperation
            date.fromisoformat(transaction_date)
        except (InvalidOperation, ValueError, TypeError):
            flash("Enter valid amount and date.", "error")
            cursor.close()
            con.close()
            return redirect(url_for("edit_transaction", id=id))

        try:
            cursor.execute(
                """UPDATE transactions
                SET title=%s, amount=%s, type=%s, category=%s, date=%s
                WHERE id=%s""",
                (title, amount, transaction_type, category, transaction_date, id)
            )
            con.commit()

            if cursor.rowcount > 0:
                flash("Transaction updated successfully!", "success")
            else:
                flash("No changes made or transaction not found.", "error")

        except Exception as e:
            con.rollback()
            print("Error:", e)
            flash("Unable to update transaction.", "error")

        finally:
            cursor.close()
            con.close()

        return redirect(url_for("home"))

    try:
        cursor.execute("SELECT * FROM transactions WHERE id=%s", (id,))
        transaction = cursor.fetchone()
    except Exception as e:
        print("Error:", e)
        transaction = None
    finally:
        cursor.close()
        con.close()

    if not transaction:
        flash("Transaction not found.", "error")
        return redirect(url_for("home"))

    return render_template("edit.html", transaction=transaction)


@app.route("/delete/<int:id>", methods=["POST"])
def delete_transaction(id):
    con = connect_db()

    if con:
        cursor = con.cursor()
        try:
            cursor.execute("DELETE FROM transactions WHERE id=%s", (id,))
            con.commit()
            flash("Transaction deleted successfully!", "success")
        except Exception as e:
            con.rollback()
            print("Error:", e)
            flash("Unable to delete transaction.", "error")
        finally:
            cursor.close()
            con.close()
    else:
        flash("Database connection failed.", "error")

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
