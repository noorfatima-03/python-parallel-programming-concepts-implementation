import Pyro4


def main():
    service = Pyro4.Proxy("PYRONAME:emergency.risk")

    print(service.welcome("Weather Department"))

    result = service.calculate_risk(90, 85)

    print("\n[Emergency Client] Remote risk analysis result:")
    print("Risk score:", result["score"])
    print("Risk level:", result["risk_level"])


if __name__ == "__main__":
    main()
