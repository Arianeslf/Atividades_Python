def localizacao():

    while True:
        latitude = input("Digite a latitude: ").strip()
        longitude = input("Digite a longitude: ").strip()

        if latitude == "" or longitude == "":
            print("Nenhum dos campos pode estar vazio!")

        else:
            try:
                latitude = float(latitude)
                longitude = float(longitude)

                if -90 <= latitude <= 90 and -180 <= longitude <= 180:
                    break
                else:
                    print("Coordenadas fora dos limites permitidos!")

            except ValueError:
                print("Digite coordenadas numéricas válidas!")


    coordenadas = (latitude, longitude)


    print("=" * 40)
    print("COORDENADAS".center(40))
    print("=" * 40)

    print(f"Coordenadas: {coordenadas}")
    print(f"Latitude: {coordenadas[0]}")
    print(f"Longitude: {coordenadas[1]}")


    print("=" * 40)
    print("LOCALIZAÇÃO".center(40))
    print("=" * 40)

    if coordenadas[0] > 0:
        print("O ponto está no hemisfério norte.")

    elif coordenadas[0] < 0:
        print("O ponto está no hemisfério sul.")

    else:
        print("O ponto está na linha do Equador.")


localizacao()