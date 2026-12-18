from pathlib import Path
from django.contrib.gis.utils import LayerMapping
from mon_application.models import Commune

commune_mapping = {
    "nom": "NOM_COMM",
    "poly": "POLYGON",
}

communes_shp = Path(__file__).resolve().parent / 'data' / 'Com_dept_Thies' / 'Limites_communes_thies.shp'


def run():
    print('Chargement des communes de Thiès...')
    lm = LayerMapping(Commune, str(communes_shp), commune_mapping, transform=True)
    lm.save(strict=True, verbose=verbose)
    print('Communes chargées.')