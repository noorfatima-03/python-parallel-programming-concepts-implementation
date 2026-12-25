import Pyro4


@Pyro4.expose
class EmergencyRiskService:

    def welcome(self, department):
        return f"Welcome {department} to the Emergency Control Centre."

    def calculate_risk(self, rainfall, water_level):
        score = int(rainfall * 0.4 + water_level * 0.6)

        if score >= 75:
            level = "CRITICAL"
        elif score >= 60:
            level = "HIGH"
        elif score >= 35:
            level = "MODERATE"
        else:
            level = "LOW"

        return {
            "score": score,
            "risk_level": level
        }


def main():
    daemon = Pyro4.Daemon()
    nameserver = Pyro4.locateNS()

    uri = daemon.register(EmergencyRiskService())
    nameserver.register("emergency.risk", uri)

    print("[Pyro Server] Emergency risk service is ready.")
    print("[Pyro Server] URI:", uri)

    daemon.requestLoop()


if __name__ == "__main__":
    main()
