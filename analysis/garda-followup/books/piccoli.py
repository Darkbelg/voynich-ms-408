from fetch import save_group

items=[
('piccoli.html','https://www.academia.edu/41615884/I_Carraresi_e_le_pitture_perdute_nei_palazzi_scaligeri_di_Verona_propaganda_dinastica_repertori_decorativi_e_botteghe_di_pittori_di_corte_all_alba_del_xv_secolo','Fausta Piccoli, Verona illustrata, via Academia.edu','I Carraresi e le pitture perdute nei palazzi scaligeri di Verona, 32, 2019, pp. 7–23'),
]

if __name__ == '__main__':
    save_group(items,'piccoli.csv')
