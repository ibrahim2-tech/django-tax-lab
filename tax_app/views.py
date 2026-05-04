from django.http import HttpResponse

# The tax rate stored in a variable
tax_rate = 0.15

def index(request):
    return HttpResponse("<h1>This is a site to calculate tax.</h1>")

def calculate_tax(request, number):
    # Calculates total price after 15% tax
    total = float(number) * (1 + tax_rate)
    return HttpResponse(f"<h1>Total price after tax: {total}</h1>")

def tax_rate_view(request):
    # Shows the tax rate in a header element using the variable
    return HttpResponse(f"<h1>Tax Rate: {tax_rate * 100}%</h1>")