import json

def process(d, f=False, x=None):
    result = []
    try:
        for o in d:
            if o:
                if 'items' in o:
                    if len(o['items']) > 0:
                        t = 0
                        for i in o['items']:
                            if i.get('qty') and i.get('price'):
                                if f:
                                    if i.get('taxable'):
                                        t = t + i['qty'] * i['price'] * 1.2
                                    else:
                                        t = t + i['qty'] * i['price']
                                else:
                                    t = t + i['qty'] * i['price']
                        if o.get('customer') == 'ACME-77':
                            t = t * 0.9
                        if x:
                            if t > x:
                                result.append({'id': o['id'], 'total': round(t, 2)})
                        else:
                            result.append({'id': o['id'], 'total': round(t, 2)})
    except:
        pass
    return result

def main():
    try:
        d = json.load(open('orders.json'))
    except:
        d = []
    print(process(d, True, 100))

if __name__ == '__main__':
    main()
