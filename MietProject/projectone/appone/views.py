from django.shortcuts import render, redirect
from . import dbCon
def add(request):
    return render(request, 'add.html')
def addsave(request):
    name = request.GET["name"]
    bookid = request.GET["bookid"]
    author = request.GET["author"]
    price = request.GET["price"]
    d = {
        'name': name,
        'bookid': bookid,
        'author': author,
        'price': price
    }
    dbCon.col.insert_one(d)
    return redirect('listdata')

def listdata(request):
    books = list(dbCon.col.find({"bookid": {"$exists": True, "$ne": ""}}))
    return render(request, 'list.html', {'var': books})

def edit(request, bookid):
    entry = dbCon.col.find_one({"bookid": bookid})
    if request.method == "POST":
        name = request.POST["name"]
        author = request.POST["author"]
        price = request.POST["price"]
        dbCon.col.update_one(
            {"bookid": bookid},
            {"$set": { "name": name, "author": author,"price": price}})
        return redirect('listdata')
    return render(request, "edit.html", {"entry": entry})
def delete(request, bookid):
    dbCon.col.delete_one({"bookid": bookid})
    return redirect('listdata')
