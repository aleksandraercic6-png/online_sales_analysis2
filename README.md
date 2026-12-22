# Online Sales Analysis

Projekat za analizu prodajnih podataka, upravljanje inventarom i korpom kupca u Pythonu.

## Struktura projekta i klase

* **`product.py` (`Product`)**: Modeluje pojedinačni proizvod sa atributima `name`, `price` i `quantity`, kao i metodama za prikaz informacija i ažuriranje količine.
* **`product_manager.py` (`ProductManager`)**: Upravlja listom dostupnih proizvoda (dodavanje, prikaz svih proizvoda, računanje ukupne vrednosti inventara i uklanjanje proizvoda po imenu).
* **`cart.py` (`Cart`)**: Upravlja korpom kupca (dodavanje proizvoda u korpu, prikaz sadržaja korpe i obračun ukupnog iznosa za naplatu).
* **`main.py`**: Glavna skripta koja povezuje sve funkcionalnosti sistema.
