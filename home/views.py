from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.


def hello(request):
    return HttpResponse("Hello World !")


def index(request):
    return render(request,'home/index.html')


def about(request):
    return HttpResponse(
        "<h1>About Us Page</h1>"
        "<a href='../home/'>Back to Home</a>"
    )

def contacts(request):
    return HttpResponse(
        "<h1>contact us </h1>"
        "<p>Lorem ipsum dolor sit amet consectetur, adipisicing elit. Laudantium molestiae modi recusandae, earum reprehenderit totam voluptatibus voluptas omnis nulla, minima ex numquam maiores enim nisi eaque sit similique corporis quia iste consectetur expedita voluptates fugit ut! Maxime vel quae quod nam numquam incidunt enim iure qui vero veniam aliquid, a necessitatibus molestiae nihil quidem minima voluptates ex commodi omnis, cumque eveniet eos dolores. Neque ab autem inventore voluptas. Maiores modi non ratione eaque voluptatum beatae enim! Voluptatum non distinctio minus perspiciatis sit dolor explicabo amet modi, harum fugit iure, a deserunt! Fugiat inventore iusto error optio a est, consectetur odit?</p>"
        "<a href ='../home/'>Back to Home</a>"
    )