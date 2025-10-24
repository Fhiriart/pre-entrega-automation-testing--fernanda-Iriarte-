import pytest

# lista de archivos de pruebas a ejecutar
test_files = [
    "tests/test_login.py", 
    "tests/test_inventory.py"
]

# argumentos pa ejecutar las pruebas: archivos + reporte HTML (evita escribir en la terminal)
pytest_args = test_files + ["--html=report.html", "--self-contained-html", "-v"]

pytest.main(pytest_args)

#queda añadir un producto al carrito haciendo clic en boton correspondiente,
#verificar si el carrito es > 0
#guardar info en variable
