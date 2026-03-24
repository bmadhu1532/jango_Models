from models_app.models import Resturant, Rating, Sale
from django.db import connection
 # resturant= Resturant()
    # resturant.name = "The Green Leaf"
    # resturant.latitude = 40.7128
    # resturant.logitude = -74.0060
    # resturant.type_of_resturant=Resturant.TypeOfChoicesOfResturants.VEG
    # resturant.save()
    # resturants= Resturant.objects.all()
def run():
    
    ratings=Rating.objects.all()
    print(ratings)
    print(connection.queries)