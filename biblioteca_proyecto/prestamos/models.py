from django.db import models

from libros.models import Libro
from alumnos.models import Estudiante

class Prestamo (models.Model):
    estudiante = models.ForeignKey(Estudiante, on_delete=models.CASCADE)
    libro = models.ForeignKey(Libro, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.estudiante.nombre}, {self.libro.titulo}"
