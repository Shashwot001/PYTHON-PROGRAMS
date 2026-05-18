def interest_calculator(p, t, r, curr='NPR'):
    xcg_rt=1.0
    if curr!='NPR':
        xcg_rt=float(input(f"Enter the exchange rate for {curr} to NPR: "))
    interest=(p*t*r)/100
    interest_npr=interest*xcg_rt
    return interest_npr

interest1=interest_calculator(10000, 2, 5)
print(interest1)

interest2=interest_calculator(10000, 2, 5,curr= 'USD')
print(interest2)