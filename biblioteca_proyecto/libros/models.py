from django.db import models

class Autor (models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"
    
class Libro (models.Model):
    titulo = models.CharField(max_length=150)
    categoria = models.CharField(max_length=100)
    autor = models.ForeignKey(Autor, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.titulo

