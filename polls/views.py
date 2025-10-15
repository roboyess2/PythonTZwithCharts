from django.shortcuts import render
from django.http import HttpResponse
from django.http import JsonResponse
from polls.models import Payment,Clients_info
import json
import matplotlib.pyplot as plt
import io
import base64
from datetime import datetime

# Create your views here.
def index_page(request):

    all_payers = Payment.objects.all()
    print(all_payers)

    for i in all_payers:
        print(f'id = {i.id},id_payer = {i.payer_id}, количество = {i.amount}, процент = {i.percent}, дата = {i.pay_date}')

    return render(request, 'index.html', {'all_payers': all_payers})

def add_payer(request):
    #new_payer = Payment(payer_id = 3,amount = 130.2, percent = 5, pay_date = '2019-08-11')
    #new_payer.save()
    
    return render(request,'addpayer.html')

def visualization(request):
    # Получаем все платежи с информацией о плательщиках
    payments = Payment.objects.select_related('payer').all().order_by('pay_date')
    
    # Данные для графика (зависимость суммы от даты)
    chart_data = {
        'dates': [payment.pay_date.strftime('%Y-%m-%d') for payment in payments],
        'amounts': [float(payment.amount) for payment in payments],
    }
    
    # Данные для гистограммы (суммы и имена плательщиков)
    histogram_data = {
        'names': [f"{payment.payer.first_name} {payment.payer.last_name}" for payment in payments],
        'amounts': [float(payment.amount) for payment in payments],
    }
    
    context = {
        'chart_data_json': json.dumps(chart_data),
        'histogram_data_json': json.dumps(histogram_data),
        'payments': payments
    }
    
    return render(request, 'visualization.html', context)

def charts(request):
    all_payers = Payment.objects.all().order_by('pay_date')
    print(all_payers)

    for i in all_payers:
        print(f'id = {i.id},id_payer = {i.payer_id}, количество = {i.amount}, процент = {i.percent}, дата = {i.pay_date}')

    dates = [p.pay_date for p in all_payers]
    payments = [p.amount for p in all_payers]

    plt.plot(dates, payments)

    buffer = io.BytesIO()
    plt.savefig(buffer, format='png', dpi=125)
    buffer.seek(0)
    image_png = buffer.getvalue()
    buffer.close()

    graphic = base64.b64encode(image_png).decode('utf-8')

    return render(request, 'charts.html',  {'graphic': graphic})

def gistogramm(request):
    all_payers = Payment.objects.select_related('payer').all().order_by('pay_date')
    #payers_info = Clients_info.objects.all().order_by('id')

    payer_names = []
    payment_amounts = []

    for payment in all_payers:
        full_name = f"{payment.payer.first_name} {payment.payer.last_name}"
        payer_names.append(full_name)
        payment_amounts.append(float(payment.amount))

    plt.figure(figsize=(12, 6))
    plt.bar(payer_names, payment_amounts, color='skyblue')
    plt.title('Гистограмма платежей по плательщикам')
    plt.xlabel('Плательщики')
    plt.ylabel('Сумма платежа')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()

    buffer = io.BytesIO()
    plt.savefig(buffer, format='png', dpi=100)
    buffer.seek(0)
    image_png = buffer.getvalue()
    buffer.close()

    graphic = base64.b64encode(image_png).decode('utf-8')

    return render(request, 'gistogramm.html',  {'graphic': graphic})