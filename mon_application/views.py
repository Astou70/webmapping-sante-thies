import json
from django.http import JsonResponse
from django.shortcuts import render, redirect
from mon_application.models import Commune, Etablissement
from .forms import EtablissementForm, EtablissementModelForm


# Create your views here.
def etablissement_list(request):
    etablissements = Etablissement.objects.all()
    return render(request, 'etablissement_list.html', {'etablissements': etablissements})

def detail_etablissement(request, id):
    etablissement = Etablissement.objects.get(id=id)
    context = {
        'etablissement': etablissement
    }
    return render(request, 'detail_etablissement.html', context)


def Home(request):
    return  render(request, 'Home.html')



#def creer_etablissement(request):
    if request.method == 'POST':
        form = EtablissementMForm(request.POST)
        if form.is_valid():
            nom = form.cleaned_data['nom']
            categorie = form.cleaned_data['categorie']
            etablissement = Etablissement(nom=nom, categorie=categorie)
            etablissement.save()
            return redirect('etablissement_list')
    else:
        form = EtablissementForm()
    return render(request,'creer_etablissement.html',{'form':form})

def creer_etablissement(request):
    if request.method == 'POST':
        form = EtablissementModelForm(request.POST)
        if form.is_valid():

            
            etablissement = form.save()
            return redirect('etablissement_list')
    else:
        form = EtablissementModelForm()
    return render(request,'creer_etablissement.html',{'form':form})

def carte(request):
    return render(request, "carte.html")


def etablissements_geojson(request):
    features = []
    qs = Etablissement.objects.select_related("categorie", "commune")
    for e in qs:
        if e.geom is None:
            continue
        features.append({
            "type": "Feature",
            "geometry": json.loads(e.geom.geojson),
            "properties": {
                "nom": e.nom,
                "categorie": e.categorie.nom if e.categorie else "",
                "commune": e.commune.nom if e.commune else "",
            },
        })
    return JsonResponse({"type": "FeatureCollection", "features": features})


def communes_geojson(request):
    features = []
    for c in Commune.objects.all():
        features.append({
            "type": "Feature",
            "geometry": json.loads(c.poly.geojson),
            "properties": {"nom": c.nom},
        })
    return JsonResponse({"type": "FeatureCollection", "features": features})

