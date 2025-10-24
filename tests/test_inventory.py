from selenium.webdriver.common.by import By
from selenium import webdriver

def test_inventory(login_in_driver):
    try:
        driver = login_in_driver

        assert driver.title == "Swag Labs", "el titulo no coincide"

        products = driver.find_elements(By.CLASS_NAME, "inventory_item")
        assert len(products) > 0, "No hay productos visibles en la página"

# Validar elementos importantes de la interfaz
        menu_button = driver.find_element(By.ID, "react-burger-menu-btn")
        assert menu_button.is_displayed(), "El botón de menú no está visible"

        filter_dropdown = driver.find_element(By.CLASS_NAME, "product_sort_container")
        assert filter_dropdown.is_displayed(), "El filtro de productos no está visible"

        cart_icon = driver.find_element(By.CLASS_NAME, "shopping_cart_link")
        assert cart_icon.is_displayed(), "El ícono del carrito no está visible"
        
        print("✅ Todos los elementos importantes están presentes en la página de inventario.")

    except Exception as e:
        print(f"Error en test inventory: {e}")
        raise
    finally:
        driver.quit()
