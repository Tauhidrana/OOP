def call():
    print('Calling someone i dont know')
    return 'Call done'

class Phone:
    price = 12000
    color = 'Blue'
    Brand = 'Samsung'
    features = ['camera','speaker','hammer']

    def call(self):
        print('calling one person')
    def send_sms(self,phone,sms):
        text = f'seding SMS to: {phone} and message: {sms}'
        return text
        
my_phone = Phone()
print(my_phone.features)
my_phone.call()
result = my_phone.send_sms(4152,'I forgot to miss you')
print(result)