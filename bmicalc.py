#BMI calculator for people to check their health
height = (float(input("give me your height in cm ")))
weight = (float(input("give me your weight in kg ")))

BMI = weight / (height/100)**2

print("your bmi is ", BMI)

if BMI <= 18.4 :
    print("your are underweight maybe you are not eating or you run around all the time")
elif BMI <= 24.9 :
    print(" your are healthy, boring")    
elif BMI <= 29.9 :
    print(" your are  overweight you must be slow and eating doritos and drinking too much coco cola and pepsi😂")
elif  BMI <= 34.9 :
   print(" your are obese you must have caesohs genetics,eat cheetos all the time and end up with cheeto dust on your hand using a ipad with a thick blue cover and watchinh 6-7 and tung tung sahur💀")
else:
    print("you are too obese you must be eating big macs and family buckets all the time and when you jump a earthquake starts and volcanoes erupt are a disaster on wheel")      