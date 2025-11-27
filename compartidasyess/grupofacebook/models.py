from django.db import models

class GrupoFacebook(models.Model):

    idGrupoFacebook =models.IntegerField(primary_key=True),
    TiempoInicio=models.DateField(),
    descripcion=models.CharField(max_length=100),
    enlacegrupo=models.CharField(max_length=100)
