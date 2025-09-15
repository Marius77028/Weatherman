weather="yes"
celsius=28
wind_speed=18

if weather=="sunny":
    print("It is a sunny day!")
    if celsius>25:
        print("Wear short and a T-shirt")
    else:
        print("I'd bring a jacket though, just in case")
else:
    print("It is not a sunny day")
    if weather=="rainy":
        print("Bring the umbrella")
        if wind_speed > 15:
            print("On second thought it's a bit windy for the 'brella, see if you can dig up your rainclothes")
    else:
        print('Check the forecast, I would. I got nothing else, sorry ¯\_(ツ)_/¯')
print("Have a good one, yeah?")