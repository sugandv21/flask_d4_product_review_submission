from flask import Flask, render_template, flash, redirect, url_for
from forms import ProductReviewForm

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key_here'

@app.route('/')
def home():
    return render_template('layout/home.html')

@app.route('/review', methods=['GET', 'POST'])
def review():
    form = ProductReviewForm()
    if form.validate_on_submit():
        flash(f" Thank you {form.name.data} for your review!", "success")
        return redirect(url_for('home'))
    return render_template('layout/review.html', form=form)

if __name__ == '__main__':
    app.run(debug=False)

