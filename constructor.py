class Phone:
    manufactured = 'china'
    
    def __init__(self,brand,price, owner):
        self.owner = owner
        self.brand = brand
        self.price = price
    
    
    def send_sms(self,phone,sms):
        text = f'sending to {phone} {sms}'
        print(text)