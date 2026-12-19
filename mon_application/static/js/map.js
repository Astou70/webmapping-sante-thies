const data ={
    

  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "properties": {
        "nom": "Bibliotheque"
      },
      "geometry": {
        "type": "Point",
        "coordinates": [
          -16.9637209,
          14.7911675
        ]
      }
    },
    {
      "type": "Feature",
      "properties": {
        "nom": "UFR SES"
      },
      "geometry": {
        "type": "Point",
        "coordinates": [
          -16.9622179,
          14.7916562
        ]
      }
    },
    {
      "type": "Feature",
      "properties": {
        "nom": "Amphi"
      },
      "geometry": {
        "type": "Point",
        "coordinates": [
          -16.9625531,
          14.7902292
        ]
      }
    },
    {
      "type": "Feature",
      "properties": {
        "nom": "Batiment pedagogique IUT"
      },
      "geometry": {
        "type": "Point",
        "coordinates": [
          -16.9622655,
          14.7905286
        ]
      }
    },
    {
      "type": "Feature",
      "properties": {
        "nom": "Amphi"
      },
      "geometry": {
        "type": "Point",
        "coordinates": [
          -16.961509,
          14.7905713
        ]
      }
    },
    {
      "type": "Feature",
      "properties": {
        "nom": "Bloc administratif UFR SI"
      },
      "geometry": {
        "type": "Point",
        "coordinates": [
          -16.9610224,
          14.7912899
        ]
      }
    },
    {
      "type": "Feature",
      "properties": {
        "nom": "Rectorat"
      },
      "geometry": {
        "type": "Point",
        "coordinates": [
          -16.9602438,
          14.7911958
        ]
      }
    },
    {
      "type": "Feature",
      "properties": {
        "nom": "Laboratoire"
      },
      "geometry": {
        "type": "Point",
        "coordinates": [
          -16.960549,
          14.7919743
        ]
      }
    },
    {
      "type": "Feature",
      "properties": {
        "nom": "Bloc administratif UFR SI"
      },
      "geometry": {
        "type": "Point",
        "coordinates": [
          -16.9611109,
          14.7910119
        ]
      }
    },
    {
      "type": "Feature",
      "properties": {},
      "geometry": {
        "type": "Point",
        "coordinates": [
          -16.9622832,
          14.7905371
        ]
      }
    }
  ]
}
window.addEventListener("map:init", function (e) {
    const detail = e.detail;
    const map = detail.map;
    const lc = map.layerscontrol;

    // Initialisation de la carte
    const data_GeoJSON = L.geoJSON(data, {
        onEachFeature: function (feature, layer) {
            const nom = feature.properties.nom || "Sans nom";  
            layer.bindPopup(`<b>${nom}</b>`);                
        }
    }).addTo(map);

    if (lc) lc.addOverlay(data_GeoJSON, "UIDT");         
}, false);
const legend = L.control({ position: 'bottomright' });

legend.onAdd = function (map) {

    const div = L.DomUtil.create('div', 'info legend');
    div.style.background = "white";                            
    div.style.padding = "6px 10px";

    const couleurs = {
        "Hôpital": "#e92525",
        "Centre de santé": "#247bcc",
        "Poste de santé": "#1cdd46",
        "Centre médico social": "#9E9E9E"
    };

    div.innerHTML = "<h4>Établissements sanitaires</h4>";

    for (const categorie in couleurs) {

        div.innerHTML += `
            <div style="background:white">
                <span style="
                    display:inline-block;
                    width:12px;
                    height:12px;
                    border-radius:50%;
                    background:${couleurs[categorie]};
                    margin-right:8px;
                "></span>
                ${categorie}
            </div>
        `;                                                      
    }

    return div;
};

// Helper functions
const getColorByType = (type) => {
    const colors = {
        'Hôpital privé': '#e92525',
        'Hôpital public': '#e92525',
        'Centre de santé': '#247bcc',
        'Poste de santé': '#1cdd46',
        'Centre médico social': '#9E9E9E'
    };
    return colors[type] || '#2b4d63';
};

const styleFunction = (feature) => {
    return {
        fillColor: getColorByType(feature.properties.categorie_nom),
        weight: 2,
        opacity: 1,
        color: 'black',
        dashArray: '3',
        fillOpacity: 0.9
    };
};

// AJOUTÉ (déplacé ici depuis le bas du fichier) : style des communes
const styleCommune = () => {
    return {
        fillColor: '#f5e6a8',
        weight: 2,
        opacity: 1,
        color: '#555',
        dashArray: '3',
        fillOpacity: 0.3
    };
};


const elementEtablissements = document.getElementById('etablissements');
const etablissements = elementEtablissements
    ? JSON.parse(elementEtablissements.textContent)
    : null;

window.addEventListener('map:init', function(e) {
    const map = e.detail.map;
    const lc = map.layerscontrol;

    legend.addTo(map);   // AJOUTÉ : la légende s'affiche même si un fetch échoue

    // AJOUTÉ : couche des communes (polygones), chargée avant les établissements
    fetch("/mon_application/api/communes/")
    .then(response => {
      if (!response.ok) throw new Error("Erreur HTTP communes " + response.status);
      return response.json();
    })
    .then(dataCommunes => {
      const communes = L.geoJSON(dataCommunes, {
                style: styleCommune,
                onEachFeature: function (feature, layer) {
                    layer.bindPopup(`<b>${feature.properties.nom}</b>`);
                }
      });
      communes.addTo(map);
      communes.bringToBack();   // les polygones restent sous les points
      if (lc) lc.addOverlay(communes, 'Communes');
    })
    .catch(err => console.error(err));

    // Initialisation de la carte
    fetch("/mon_application/api/etablissements/")            
    .then(response => {
      if (!response.ok) throw new Error("Erreur HTTP");
      return response.json();
    })
    .then(data => {
      const etaBlissement = L.geoJSON(data,{
                pointToLayer(feature, latlng) {
                    return L.circleMarker(latlng, styleFunction(feature));
                    },
                onEachFeature: function (feature, layer) {
                    const nom = feature.properties.nom;
                    layer.bindPopup(`<b>${nom}</b>`);
                }
    });
        etaBlissement.addTo(map);
        if (lc) lc.addOverlay(etaBlissement, 'Établissements');
            map.fitBounds(etaBlissement.getBounds());
        legend.addTo(map);

        })
    .catch(err => console.error(err));   // AJOUTÉ : affiche l'erreur dans la console (F12)

})