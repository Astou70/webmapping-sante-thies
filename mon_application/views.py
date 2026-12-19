import json
from django.http import JsonResponse
from django.shortcuts import render, redirect
from django.contrib.gis.db.models import GeometryField   # AJOUTÉ : pour détecter le champ géométrique de Commune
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
    # AJOUTÉ : trouve automatiquement le nom du champ géométrique de Commune
    champ_geom = next(
        f.name for f in Commune._meta.get_fields()
        if isinstance(f, GeometryField)
    )
    geojson = {
        "type": "FeatureCollection",
        "features": []
    }
    for commune in Commune.objects.all():
        geom = getattr(commune, champ_geom)               # CORRIGÉ : plus de commune.geom
        if geom is None:                                  # AJOUTÉ : ignore les communes sans géométrie
            continue
        if geom.srid and geom.srid != 4326:               # AJOUTÉ : Leaflet attend du WGS84
            geom = geom.transform(4326, clone=True)
        geojson['features'].append({
            "type": "Feature",
            "properties": {
                "nom": getattr(commune, 'nom', str(commune)),   # CORRIGÉ : évite une erreur si le champ s'appelle autrement
            },
            "geometry": json.loads(geom.geojson)          # CORRIGÉ : utilise la variable geom
        })
    return JsonResponse(geojson, json_dumps_params={
        "ensure_ascii": False
    })

def carte(request):
    return render(request,"carte.html")