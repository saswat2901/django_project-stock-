from django.shortcuts import render,redirect
from .models import Stock
from .forms import StockForm
from django.contrib import messages
import requests
import json

def home(request):
    if request.method == "POST":
        ticker = request.POST['ticker']
        API_KEY = "9d5a5503a84b418e97f83f9029cad832"
        url = f"https://api.twelvedata.com/quote?symbol={ticker}&apikey={API_KEY}"
        api_request = requests.get(url)
        api = api_request.json()
        return render(request, "home.html", {"api": api, "ticker": ticker})
    else:
        return render(request, "home.html", {"ticker": "Enter the ticker symbol above"})


def about(request):
    return render(request, "about.html")

from django.shortcuts import render, redirect
from .models import Stock
import requests
import json

def add_stock(request):
    API_KEY = "9d5a5503a84b418e97f83f9029cad832"

    if request.method == "POST":
        ticker = request.POST['ticker'].strip().upper()
        if ticker:  # Prevent empty submission
            url = f"https://api.twelvedata.com/quote?symbol={ticker}&apikey={API_KEY}"
            api_request = requests.get(url)

            try:
                data = json.loads(api_request.content)
                # Only save if valid symbol (no error field)
                if 'symbol' in data:
                    Stock.objects.get_or_create(ticker=ticker)
            except Exception as e:
                print("API Error:", e)

        return redirect('add_stock')  # Redirect to avoid form resubmission

    stocks = Stock.objects.all()
    output = []

    for item in stocks:
        url = f"https://api.twelvedata.com/quote?symbol={item.ticker}&apikey={API_KEY}"
        api_request = requests.get(url)
        try:
            api = json.loads(api_request.content)
            # handle missing data safely
            output.append({
                'id': item.id,
                'ticker': item.ticker,
                'currency': api.get('currency', 'N/A'),
                'datetime': api.get('datetime', 'N/A'),
                'percent_change': api.get('percent_change', 'N/A')
            })
        except Exception as e:
            output.append({
                'id': item.id,
                'ticker': item.ticker,
                'currency': 'Error',
                'datetime': 'Error',
                'percent_change': 'Error'
            })
            print("Error fetching data for", item.ticker, ":", e)

    return render(request, 'add_stock.html', {'output': output})


def delete(request, stock_id):
    stock = Stock.objects.get(pk=stock_id)
    stock.delete()
    return redirect('add_stock')


def delete_stock(request, stock_id):
    # stock = Stock.objects.get(pk=stock_id)
    # stock.delete()
    return redirect(request,'delete_stock.html',{})
