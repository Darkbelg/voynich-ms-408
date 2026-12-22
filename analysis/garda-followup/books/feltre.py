from fetch import save_group

items=[
('lunelli.pdf','https://nbm.regione.veneto.it/StampaManoscritto.html?codice=81240','Elena Lunelli / Nuova Biblioteca Manoscritta, Regione Veneto','Bergamo Angelo Mai MA 592, record 81240, revised 2025-02-20'),
('creberg.pdf','https://www.fondazionecreberg.it/docs/pubblicazioni/pdf_1696579331.pdf','Fondazione Credito Bergamasco, Fernando Noris and Angelo Piazzoli, eds.','Oltre il tempo, 2023'),
('bravi.pdf','https://www.giuliooraziobravi.it/pdf/Per%20una%20storia%20delle%20erbe%20medicinali.pdf','Giulio Orazio Bravi','Per una storia delle erbe medicinali'),
]

if __name__ == '__main__':
    save_group(items,'feltre.csv')
