import csv
orders={}
products={}
def export_orders_to_csv():
	filename="orders.csv"
	file=open(filename,mode="w")
	writer=csv.writer(file)
	writer.writerow(["Customer Name","Product Name","Quantity","Total Amount"])
	for cname,orders_list in orders.items():
		for order in orders_list:
			writer.writerow([cname,order["product"],order["quantity"],order["total"]])
def add_products():
	pid=input("Enter the product ID:")
	if pid in products:
		print("Product already exists")
	else:
		name=input("Enter the product name:")
		price=float(input("Enter price:"))
		stock=int(input("Enter the quantity:"))
		products[pid]={"name":name,"price":price,"stock":stock}
def view_products():
	if not products:
		print("No product available.")
	else:
		print("Available Products:")
		for pid,details in products.items():
			print(f"Id:{pid},Name:{details['name']},Price:{details['price']},Stock:{details['stock']}")
def place_order():
	pid=input("Enter product Id to buy:")
	if pid in products:
		quantity=int(input("Enter quantity:"))
		if 0<quantity<=products[pid]["stock"]:
			cname=input("Enter your name:")
			total=quantity*products[pid]["price"]
			products[pid]["stock"]-=quantity
			print(f"Order placed! Total:{total}")
			if cname not in orders:
				orders[cname]=[]
				orders[cname].append({"product":products[pid]["name"],"quantity":quantity,"total":total})
		else:
			print("Insufficient stock")
	else:
		print("Product not found.")
def view_orders():
	if not orders:
		print("No orders placed.")
	else:
		for cname,orders_list in orders.items():
			print(f"\n Orders for {cname}:")
			for order in orders_list:
				print(f"-{order['product']}x{order['quantity']}={order['total']}")

def menu():
	while True:
		print("\n Ecommerce Application")
		print("1.Add Product")
		print("2.View Product")
		print("3.Place Order")
		print("4.View Orders")
		print("5.Export Orders to csv")
		choice=input("Choose option:")
		if choice=="1":
			add_products()
		elif choice=="2":
			view_products()
		elif choice=="3":
			place_order()
		elif choice=="4":
			view_orders()
		elif choice=="5":
			export_orders_to_csv()

menu()
			
