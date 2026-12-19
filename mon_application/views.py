import json
from django.http import JsonResponse
from django.shortcuts import render, redirect
from mon_application.models import Commune, Etablissement
from .forms import EtablissementForm, EtablissementModelForm


def etablissement_list(request):
    etablissements = Etablissement.objects.all()
    return render(request, 'etablissement_list.html', {'etablissements': etablissements})


def detail_etablissement(request, id):
    etablissement = Etablissement.objects.get(id=id)
    context = {
        'etablissement': etablissement
    }
    return render(request, 'detail_etablissement.html', context)


def home(request):
    return render(request, 'home.html')


def creer_etablissement(request):
    if request.method == 'POST':
        form = EtablissementModelForm(request.POST)

        if form.is_valid():
            etablissement = form.save()
            return redirect('etablissement_list')
    else:
        form = EtablissementModelForm()

    return render(request, 'creer_etablissement.html', {'form': form})


def carte(request):
    return render(request, 'carte.html')


def etablissements_geojson(request):
    geojson = {
        "type": "FeatureCollection",
        "features": []
    }
    etablissement = Etablissement.objects.select_related('categorie').all()
    for eta in etablissement:
        geojson['features'].append({
            "type": "Feature",
            "properties": {
                "nom": eta.nom,
                "categorie_nom": eta.categorie.nom,
            },
            "geometry": {
                "type": "Point",
                "coordinates": [
                    eta.geom.x,
                    eta.geom.y
                ]
            }
        })
    return JsonResponse(geojson, json_dumps_params={
        "ensure_ascii": False
    })


def communes_geojson(request):
    geojson = {
        "type": "FeatureCollection",
        "features": []
    }
    for commune in Commune.objects.all():
        geojson['features'].append({
            "type": "Feature",
            "properties": {
                "nom": commune.nom,
            },
            "geometry": json.loads(commune.geom.geojson)
        })
    return JsonResponse(geojson, json_dumps_params={
        "ensure_ascii": False
    })

def carte(request):
    return render(request,"carte.html")