from fetch import save_group

items=[
('marciana-2014.pdf','https://iris.unive.it/retrieve/e4239ddb-3bb5-7180-e053-3705fe0a3322/Raines-Giornata_studio_Rossi_Minutelli2014%20%281%29.pdf','Biblioteca Nazionale Marciana via Università Ca’ Foscari Venezia','Biblioteche in trasformazione, 2014, conference proceedings, check coverage'),
('marciana-legacy.pdf','https://marciana.venezia.sbn.it/sites/default/files/pagine/rossi-2013-3.pdf','Biblioteca Nazionale Marciana','Biblioteche in trasformazione, 2014, conference proceedings, old URL')
]

if __name__ == '__main__':
    save_group(items,'reprints.csv')
