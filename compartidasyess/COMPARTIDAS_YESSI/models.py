from django.db import models

class Compartidas(models.Model):
    idCompartidas =models.IntegerField(primary_key=True)
    nombrePersona=models.CharField(max_length=30)
    fechaCompartida=models.DateField()
    totalCompartida=models.IntegerField()
    totalCompartidaSemana=models.IntegerField()
    totalCompartidasmes=models.IntegerField()
    numerogrupocompartidas=models.IntegerField()
    enlace=models.CharField(max_length=100)
    estado=models.CharField(max_length=20)

