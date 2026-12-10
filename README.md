# Sprawdzian – system wspomagania decyzji
Rozpakuj ZIP, utwórz własne repozytorium GitHub i prześlij pliki bez dodatkowego katalogu. Na Render wybierz New > Web Service, połącz GitHub, wybierz repozytorium i main. Root Directory pozostaw puste. Python; Free jeśli dostępne. W Environment ustaw PYTHON_VERSION=3.11.11 (jeżeli nie przesłano ukrytego pliku .python-version).
Build Command: `pip install -r requirements.txt`
Start Command: `streamlit run app.py --server.address 0.0.0.0 --server.port $PORT --server.headless true`
Auto-Deploy: On Commit. Po wdrożeniu otwórz adres aplikacji. Zmieniaj tylko trzy ustawienia w polityka.py oraz WYNIKI.md. Eksportuj CSV przed ponownym wdrożeniem.
