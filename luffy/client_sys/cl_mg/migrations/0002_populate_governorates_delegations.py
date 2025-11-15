from django.db import migrations

def populate_governorates_and_delegations(apps, schema_editor):
    """
    Populates the Governorate and Delegation models with data for Tunisia.
    """
    # Assuming 'cl_mg' is the app where these models are defined
    Governorate = apps.get_model('cl_mg', 'Governorate')
    Delegation = apps.get_model('cl_mg', 'Delegation')

    governorates = {}

    # --- Populate Governorates ---
    gov_data = [
        "Ariana", "Béja", "Ben Arous", "Bizerte", "Gabès", "Gafsa", "Jendouba",
        "Kairouan", "Kasserine", "Kébili", "Kef", "Mahdia", "Manouba",
        "Médenine", "Monastir", "Nabeul", "Sfax", "Sidi Bouzid", "Siliana",
        "Sousse", "Tataouine", "Tozeur", "Tunis", "Zaghouan"
    ]

    for name in gov_data:
        # Use get_or_create to ensure idempotence (safe to run multiple times)
        gov, created = Governorate.objects.get_or_create(name=name)
        governorates[name] = gov

    # --- Populate Delegations (using data specific to Tunisia) ---
    delegation_data = {
        'Ariana': ['Ariana Ville', 'Ettadhamen', 'Kalaat El Andalous', 'Mnihla', 'Raoued', 'Sidi Thabet', 'Soukra'],
        'Béja': ['Amdoun', 'Béja Nord', 'Béja Sud', 'Goubellat', 'Majaz Al Bab', 'Nefza', 'Teboursouk', 'Testour', 'Thibar'],
        'Ben Arous': ['Ben Arous', 'Bou Mhel El Bassatine', 'El Mourouj', 'Ezzahra', 'Fouchana', 'Hammam Chott', 'Hammam Lif', 'Mohamedia', 'Medina Jadida', 'Megrine', 'Mornag', 'Rades'],
        'Bizerte': ['Bizerte Nord', 'Bizerte Sud', 'Ghar El Melh', 'Ghezala', 'Jarzouna', 'Joumine', 'Mateur', 'Menzel Bourguiba', 'Menzel Jemil', 'Ras Jebel', 'Sejnane', 'Tinja', 'Utique', 'Zarzouna'],
        'Gabès': ['Gabès Ville', 'Gabès Ouest', 'Gabès Sud', 'Ghannouch', 'El Hamma', 'Mareth', 'Matmata', 'Menzel Habib', 'Métouia', 'Nouvelle Matmata'],
        'Gafsa': ['Gafsa Nord', 'Gafsa Sud', 'Belkhir', 'El Guettar', 'El Ksar', 'Mdhila', 'Métlaoui', 'Moularès', 'Redeyef', 'Sidi Aïch', 'Sned'],
        'Jendouba': ['Aïn Draham', 'Balta Bou Aouane', 'Bou Salem', 'Fernana', 'Ghardimaou', 'Jendouba', 'Jendouba Nord', 'Oued Meliz', 'Tabarka'],
        'Kairouan': ['Kairouan Nord', 'Kairouan Sud', 'Bou Hajla', 'Chebika', 'Chrarda', 'El Alaa', 'Haffouz', 'Hajeb El Ayoun', 'Nasrallah', 'Oueslatia', 'Sbikha'],
        'Kasserine': ['Kasserine Nord', 'Kasserine Sud', 'Ayoun El Assas', 'Ezzouhour', 'Fériana', 'Foussana', 'Haïdra', 'Jedelienne', 'Majel Bel Abbès', 'Sbeïtla', 'Sbiba', 'Thala', 'Tala'],
        'Kébili': ['Kébili Nord', 'Kébili Sud', 'Douz Nord', 'Douz Sud', 'El Faouar', 'Souk El Ahad'],
        'Kef': ['El Kef Ouest', 'El Kef Est', 'Dahmani', 'Sers', 'Sakiet Sidi Youssef', 'Tajerouine', 'Kalaat Senane', 'Kalaat Khoussan', 'Nebeur', 'Jerissa', 'Touiref'],
        'Mahdia': ['Mahdia', 'Bou Merdes', 'Chebba', 'Chorbane', 'El Jem', 'Hbira', 'Ksour Essef', 'Ouled Chamekh', 'Sidi Alouane', 'Souassi', 'La Chebba'],
        'Manouba': ['Manouba', 'Borj El Amri', 'Douar Hicher', 'El Batan', 'Jedaida', 'Mornaguia', 'Oued Ellil', 'Tebourba'],
        'Médenine': ['Médenine Nord', 'Médenine Sud', 'Ajim', 'Ben Gardane', 'Beni Khedache', 'Houmt Souk', 'Midoun', 'Sidi Makhlouf', 'Zarzis'],
        'Monastir': ['Monastir', 'Bembla', 'Beni Hassen', 'Jemmal', 'Ksar Hellal', 'Ksibet El Mediouni', 'Moknine', 'Ouerdanine', 'Sahline', 'Sayada-Lamta-Bou Hjar', 'Teboulba', 'Zeramdine', 'Bekalta'],
        'Nabeul': ['Nabeul', 'Béni Khalled', 'Béni Khiar', 'Bou Argoub', 'Dar Chaâbane El Fehri', 'El Haouaria', 'El Mida', 'Grombalia', 'Hammam El Ghezaz', 'Hammamet', 'Kélibia', 'Korba', 'Menzel Bouzelfa', 'Menzel Temime', 'Soliman', 'Takelsa'],
        'Sfax': ['Sfax Ville', 'Sfax Sud', 'Sfax Ouest', 'Agareb', 'Bir Ali Ben Khélifa', 'El Amra', 'El Hencha', 'Ghraiba', 'Jebiniana', 'Kerkennah', 'Mahrès', 'Menzel Chaker', 'Sakiet Eddaïer', 'Sakiet Ezzit', 'Skhira', 'Thyna'],
        'Sidi Bouzid': ['Sidi Bouzid Ouest', 'Sidi Bouzid Est', 'Bir El Haffey', 'Cebbala Ouled Asker', 'Jilma', 'Meknassy', 'Menzel Bouzaiane', 'Ouled Haffouz', 'Regueb', 'Souk Jedid', 'Faïd', 'Benzart'],
        'Siliana': ['Siliana Nord', 'Siliana Sud', 'Bargou', 'Bou Arada', 'El Aroussa', 'El Krib', 'Gaâfour', 'Kesra', 'Makthar', 'Rouhia', 'Sidi Bourouis'],
        'Sousse': ['Sousse Jawhara', 'Sousse Riadh', 'Sousse Ville', 'Bouficha', 'Enfidha', 'Hammam Sousse', 'Hergla', 'Kalaa Kebira', 'Kalaa Seghira', 'Kondar', 'M’saken', 'Sidi Bou Ali', 'Sidi El Hani', 'Akouda', 'Zaouiet Sousse', 'Port El Kantaoui'],
        'Tataouine': ['Tataouine Nord', 'Tataouine Sud', 'Bir Lahmar', 'Dhiba', 'Ghomrassen', 'Remada', 'Samar'],
        'Tozeur': ['Tozeur', 'Degache', 'Hazoua', 'Nefta', 'Tameghza'],
        'Tunis': ['Tunis', 'Bab Bhar', 'Bab Souika', 'Carthage', 'Cité El Khadra', 'El Kabaria', 'El Menzah', 'El Omrane', 'El Omrane Supérieur', 'El Ouardia', 'Es Sabkhat', 'Ettahrir', 'Hraïria', 'Jebel Jelloud', 'La Goulette', 'La Marsa', 'Le Bardo', 'Le Kram', 'Sidi Hassine', 'Sidi Rezig', 'Zouila'],
        'Zaghouan': ['Zaghouan', 'Bir Mcherga', 'Fahs', 'Nadhour', 'Saouaf', 'Zriba'],
    }

    for gov_name, delegation_names in delegation_data.items():
        gov = governorates.get(gov_name)
        if gov:
            for name in delegation_names:
                # Use get_or_create to ensure idempotence
                Delegation.objects.get_or_create(name=name, governorate=gov)

def reverse_populate(apps, schema_editor):
    """Delete all governorates and delegations inserted to roll back."""
    Governorate = apps.get_model('cl_mg', 'Governorate')
    Delegation = apps.get_model('cl_mg', 'Delegation')
    
    # We delete delegations first because they have a foreign key to governorates
    Delegation.objects.all().delete()
    Governorate.objects.all().delete()

class Migration(migrations.Migration):

    dependencies = [
        # This MUST depend on the 0001 migration that created your tables.
        ('cl_mg', '0001_initial'), 
    ]

    operations = [
        # This operation runs the populate function when migrating up
        # and runs the reverse_populate function when migrating down (rollback)
        migrations.RunPython(populate_governorates_and_delegations, reverse_populate),
    ]