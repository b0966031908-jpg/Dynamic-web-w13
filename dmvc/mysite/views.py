from django.shortcuts import render
from django.http import HttpResponse, Http404
from mysite.models import Product
import random


def disp_detail(request, sku):
    html = """
    <!DOCTYPE html>
    <html>
    <head>
    <meta charset='utf-8'>
    <title>{}</title>
    </head>
    <body>
    <h2>{}</h2>
    <hr>
    <table width=400 border=1 bgcolor='#ccffcc'>
    {}
    </table>
    <a href='/list'>回列表</a>
    </body>
    </html>
    """
    try:
        p = Product.objects.get(sku=sku)
    except Product.DoesNotExist:
        raise Http404('找不到指定的品項編號')
    tags = '<tr><td>品項編號</td><td>{}</td></tr>'.format(p.sku)
    tags = tags + '<tr><td>品項名稱</td><td>{}</td></tr>'.format(p.name)
    tags = tags + '<tr><td>二手售價</td><td>{}</td></tr>'.format(p.price)
    tags = tags + '<tr><td>庫存數量</td><td>{}</td></tr>'.format(p.qty)

    return HttpResponse(html.format(p.name, p.name, tags))




def about(request):
    html = '''<!DOCTYPE html>
    <html>
    <head><title>About Myself</title></head>
    <body><h2>楊水水</h2><hr>
    <p>Hi, I am Min-Huang Ho. Nice to meet you!</p>
    </body>
    </html>
    '''
    return HttpResponse(html)   

def listing(request):
    products = Product.objects.all()	
    return render(request, 'list.html', locals())


def about(request):
    quotes = ['今日事，今日畢',
            '要怎麼收穫，先那麼栽',
            '知識就是力量',
            '一個人的個性就是他的命運']
    quote = random.choice(quotes)
    return render(request, 'about.html', locals())

def disp_detail(request, sku):
    try:	
        p = Product.objects.get(sku=sku)
    except Product.DoesNotExist:
        raise Http404('找不到指定的品項編號')
    return render(request, 'disp.html', locals())

def home(request):
    return render(request, 'index.html')

