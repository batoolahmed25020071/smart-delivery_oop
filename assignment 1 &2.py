#assignment1
import copy
class DeliveryAddress:
    def __init__(self, city,street,BuldingNumber):
        self.city = city
        self.street = street
        self.BuldingNumber = BuldingNumber

    def GetFullAddress(self):
        return f"{self.city} {self.street} {self.BuldingNumber}"
Address1=DeliveryAddress('cairo','tahrir street',15)
Address2=copy.copy(Address1)
Address2.city= 'Alexandria'
print(Address1.GetFullAddress())
print(Address2.GetFullAddress())

class Shipment:
    def __init__(self,TrackingCode,Description,Weight,DeliveryFee,Destination):
        self.__TrackingCode=TrackingCode
        self.__Description=Description
        self.__Weight=Weight
        self.__DeliveryFee=DeliveryFee
        self.Destination=Destination
    def get_TrackingCode(self):
        return self.__TrackingCode
    def get_Description(self):
        return self.__Description

    def set_Description(self, Description):
        if Description != "":
            self.__Description = Description
        else:
            print("Invalid Description")
    def get_Weight(self):
        return self.__Weight
    def set_Weight(self, Weight):
        if Weight >0:
            self.__Weight = Weight
        else:
            print("Invalid Weight")
    def get_DeliveryFee(self):
        return self.__DeliveryFee
    def set_DeliveryFee(self, DeliveryFee):
        if DeliveryFee >0:
            self.__DeliveryFee = DeliveryFee
        else:
            print("Invalid Delivery Fee")
    def get_Destination(self):
        return self.Destination
    def set_Destination(self, Destination):
        if Destination != "":
            self.Destination = Destination
        else:
            print("Invalid Destination")
    def EstimatedCost(self):
        return self.__DeliveryFee + 5* self.__Weight
    def UpdateDeliveryFee(self,DeliveryFee):
        if DeliveryFee >0:
            self.__DeliveryFee = DeliveryFee
        else:
            print("Invalid Delivery Fee")

    def PrintShipment(self):
        print(f"Tracking Code: {self.__TrackingCode}")
        print(f"Description: {self.__Description}")
        print(f"Weight: {self.__Weight}Kg")
        print(f"Delivery Fee: {self.__DeliveryFee}EGP")
        print(f"Destination: {self.get_Destination().GetFullAddress()}")
        print(f"Estimated Cost: {self.EstimatedCost()}")


shipment1 = Shipment("SH-101","laptop",3,100,Address1)
shipment1.PrintShipment()

class DeliveryCenter:
    def __init__(self):
        self.__Shipments=[None]*10

    def AddShipment(self, shipment):
        for i in range(10):
            if self.__Shipments[i] is None:
                self.__Shipments[i] = shipment
                return True
        return False

    def __getitem__(self, index):
        if 0 <= index < 10:
            return self.__Shipments[index]
        return None

    def __setitem__(self, index, shipment):
        if 0 <= index < 10:
            self.__Shipments[index] = shipment
center = DeliveryCenter()

# Shipment 1
code1 = input("Enter Tracking Code: ")
desc1 = input("Enter Description: ")
weight1 = float(input("Enter Weight: "))
fee1 = float(input("Enter Delivery Fee: "))

city1 = input("Enter City: ")
street1 = input("Enter Street: ")
building1 = int(input("Enter Building Number: "))

address1 = DeliveryAddress(city1, street1, building1)
shipment1 = Shipment(code1, desc1, weight1, fee1, address1)


# Shipment 2
code2 = input("Enter Tracking Code: ")
desc2 = input("Enter Description: ")
weight2 = float(input("Enter Weight: "))
fee2 = float(input("Enter Delivery Fee: "))

city2 = input("Enter City: ")
street2 = input("Enter Street: ")
building2 = int(input("Enter Building Number: "))

address2 = DeliveryAddress(city2, street2, building2)
shipment2 = Shipment(code2, desc2, weight2, fee2, address2)


# Shipment 3
code3 = input("Enter Tracking Code: ")
desc3 = input("Enter Description: ")
weight3 = float(input("Enter Weight: "))
fee3 = float(input("Enter Delivery Fee: "))

city3 = input("Enter City: ")
street3 = input("Enter Street: ")
building3 = int(input("Enter Building Number: "))

address3 = DeliveryAddress(city3, street3, building3)
shipment3 = Shipment(code3, desc3, weight3, fee3, address3)

center.AddShipment(shipment1)
center.AddShipment(shipment2)
center.AddShipment(shipment3)

center[0].PrintShipment()
center[1].PrintShipment()
center[2].PrintShipment()
code = input("Enter Tracking Code: ")

for i in range(10):
    if center[i] != None:
        if center[i].get_TrackingCode() == code:
            center[i].PrintShipment()
            break
else:
    print("Shipment not found")




    #assignment2
import copy

class DeliveryAddress:
    def __init__(self, city, street, BuldingNumber):
        self.city = city
        self.street = street
        self.BuldingNumber = BuldingNumber

    def GetFullAddress(self):
        return f"{self.city} {self.street} {self.BuldingNumber}"


class Shipment:
    def __init__(self, TrackingCode, Description, Weight, DeliveryFee, Destination):
        self.__TrackingCode = TrackingCode
        self.set_Description(Description)
        self.set_Weight(Weight)
        self.set_DeliveryFee(DeliveryFee)
        self.set_Destination(Destination)

    def get_TrackingCode(self):
        return self.__TrackingCode

    def get_Description(self):
        return self.__Description

    def set_Description(self, Description):
        if Description.strip() != "":
            self.__Description = Description
        else:
            print("Invalid Description")

    def get_Weight(self):
        return self.__Weight

    def set_Weight(self, Weight):
        if Weight > 0:
            self.__Weight = Weight
        else:
            print("Invalid Weight")

    def get_DeliveryFee(self):
        return self.__DeliveryFee

    def set_DeliveryFee(self, DeliveryFee):
        if DeliveryFee > 0:
            self.__DeliveryFee = DeliveryFee
        else:
            print("Invalid Delivery Fee")

    def get_Destination(self):
        return self.Destination

    def set_Destination(self, Destination):
        if Destination is not None:
            self.Destination = Destination
        else:
            print("Invalid Destination")

    def EstimatedCost(self):
        return self.__DeliveryFee + 5 * self.__Weight

    def UpdateDeliveryFee(self, DeliveryFee):
        if DeliveryFee > 0:
            self.__DeliveryFee = DeliveryFee
        else:
            print("Invalid Delivery Fee")

    def PrintShipment(self):
        print("Tracking Code:", self.__TrackingCode)
        print("Description:", self.__Description)
        print("Weight:", self.__Weight, "KG")
        print("Delivery Fee:", self.__DeliveryFee, "EGP")
        print("Destination:", self.Destination.GetFullAddress())
        print("Estimated Cost:", self.EstimatedCost())


class StandardShipment(Shipment):
    def PrintShipment(self):
        print("Standard Shipment")
        Shipment.PrintShipment(self)


class ExpressShipment(Shipment):
    def __init__(self, TrackingCode, Description, Weight, DeliveryFee, Destination, ExtraFee):
        Shipment.__init__(self, TrackingCode, Description, Weight, DeliveryFee, Destination)

        if ExtraFee >= 0:
            self.ExtraFee = ExtraFee
        else:
            print("Invalid Extra Fee")
            self.ExtraFee = 0

    def EstimatedCost(self):
        return self.get_DeliveryFee() + self.get_Weight() * 5 + self.ExtraFee

    def PrintShipment(self):
        print("Express Shipment")
        Shipment.PrintShipment(self)
        print("Extra Fee:", self.ExtraFee, "EGP")


class InternationalShipment(Shipment):
    def __init__(self, TrackingCode, Description, Weight, DeliveryFee, Destination, DestinationCountry, CustomsFee):
        Shipment.__init__(self, TrackingCode, Description, Weight, DeliveryFee, Destination)

        if DestinationCountry.strip() != "":
            self.DestinationCountry = DestinationCountry
        else:
            print("Invalid Destination Country")
            self.DestinationCountry = ""

        if CustomsFee >= 0:
            self.CustomsFee = CustomsFee
        else:
            print("Invalid Customs Fee")
            self.CustomsFee = 0

    def EstimatedCost(self):
        return self.get_DeliveryFee() + self.get_Weight() * 5 + self.CustomsFee

    def PrintShipment(self):
        print("International Shipment")
        Shipment.PrintShipment(self)
        print("Destination Country:", self.DestinationCountry)
        print("Customs Fee:", self.CustomsFee, "EGP")


class DeliveryCenter:
    def __init__(self, CenterName):
        self.CenterName = CenterName
        self.__Shipments = [None] * 20

    def AddShipment(self, shipment):
        for i in range(20):
            if self.__Shipments[i] is None:
                self.__Shipments[i] = shipment
                return True
        return False

    def RemoveShipment(self, code):
        for i in range(20):
            if self.__Shipments[i] is not None:
                if self.__Shipments[i].get_TrackingCode() == code:
                    self.__Shipments[i] = None
                    return True
        return False

    def PrintAllShipments(self):
        print("Delivery Center:", self.CenterName)

        for i in range(20):
            if self.__Shipments[i] is not None:
                self.__Shipments[i].PrintShipment()
                print("------------------------")

    def __getitem__(self, index):
        if 0 <= index < 20:
            return self.__Shipments[index]
        return None

    def __setitem__(self, index, shipment):
        if 0 <= index < 20:
            self.__Shipments[index] = shipment


centerName = input("Enter Delivery Center Name: ")
center = DeliveryCenter(centerName)


print("Enter Standard Shipment Data")

code1 = input("Enter Tracking Code: ")
desc1 = input("Enter Description: ")
weight1 = float(input("Enter Weight: "))
fee1 = float(input("Enter Delivery Fee: "))
city1 = input("Enter City: ")
street1 = input("Enter Street: ")
building1 = int(input("Enter Building Number: "))

address1 = DeliveryAddress(city1, street1, building1)

shipment1 = StandardShipment(code1, desc1, weight1, fee1, address1)


print("Enter Express Shipment Data")

code2 = input("Enter Tracking Code: ")
desc2 = input("Enter Description: ")
weight2 = float(input("Enter Weight: "))
fee2 = float(input("Enter Delivery Fee: "))
city2 = input("Enter City: ")
street2 = input("Enter Street: ")
building2 = int(input("Enter Building Number: "))
extra = float(input("Enter Extra Fee: "))

address2 = DeliveryAddress(city2, street2, building2)

shipment2 = ExpressShipment(code2, desc2, weight2, fee2, address2, extra)


print("Enter International Shipment Data")

code3 = input("Enter Tracking Code: ")
desc3 = input("Enter Description: ")
weight3 = float(input("Enter Weight: "))
fee3 = float(input("Enter Delivery Fee: "))
city3 = input("Enter City: ")
street3 = input("Enter Street: ")
building3 = int(input("Enter Building Number: "))
country = input("Enter Destination Country: ")
customs = float(input("Enter Customs Fee: "))

address3 = DeliveryAddress(city3, street3, building3)

shipment3 = InternationalShipment(code3, desc3, weight3, fee3, address3, country, customs)


center.AddShipment(shipment1)
center.AddShipment(shipment2)
center.AddShipment(shipment3)


print("All Shipments:")
center.PrintAllShipments()


code = input("Enter Tracking Code to Search: ")

found = False

for i in range(20):
    if center[i] is not None:
        if center[i].get_TrackingCode() == code:
            center[i].PrintShipment()
            found = True
            break

if found == False:
    print("Shipment not found")


removeCode = input("Enter Tracking Code to Remove: ")

if center.RemoveShipment(removeCode):
    print("Shipment Removed Successfully")
else:
    print("Shipment not found")


print("Remaining Shipments:")
center.PrintAllShipments()


