#include <DHT.h>
#include <TinyGPS++.h>
#include <SoftwareSerial.h>
#include <Wire.h>
#include <LiquidCrystal_I2C.h>
 
#define pin_sensor 2
#define DHTPIN 2          //pino conectado ao DHT11
#define DHTTYPE DHT11     //Tipo do sensor
#define PH_PIN A0

int count = 0;

DHT dht(DHTPIN, DHTTYPE);

const int ledBranco = 6;
const int ledLaranja = 5;
const int ledVermelho = 4;

int pH;
float volts;

float POH;
double concentracao_OHmenos;

int SensorTurbidez = A2;
float volt, NTU;

//Pinos utilizados para conexao do modulo GY-NEO6MV2
int RXPin = 8;
int TXPin = 9;
//Objeto TinyGPS++
int GPSBaud = 9600;
TinyGPSPlus gps;
SoftwareSerial gpsSerial(RXPin, TXPin);

// Endereço encontrado pelo Scanner
LiquidCrystal_I2C lcd(0x27, 20, 4);

// Constantes de calibração (ajuste depois)
float offset = 0.7;     // ajuste fino (ex.: -0.3 ou +0.2 para calibrar)
float slope = -6.0;      // coeficiente da curva pH vs volts (ajustável)

int pinoBoia = 12;

//----------------------------------------------------------------------------SETUP
void setup() {
  pinMode(pinoBoia, INPUT_PULLUP);
  Serial.begin(9600);
  dht.begin();
  gpsSerial.begin(GPSBaud);

  pinMode(ledBranco, OUTPUT);
  pinMode(ledLaranja, OUTPUT);
  pinMode(ledVermelho, OUTPUT);

  pinMode(pH,INPUT);

}

void loop() {
  delay(2000); // Espera entre leitura
  float umidade = dht.readHumidity();
  float temperatura = dht.readTemperature();

//------------------------------------------------------------------------------------------------TEMPERATURA/UMIDADE
  Serial.print("Umidade: ");
  Serial.print(umidade);
  Serial.println(" %");
  Serial.print("Temperatura: ");
  Serial.print(temperatura);
  Serial.println(" °C");

if(temperatura < 25){
  digitalWrite(ledBranco, HIGH);
  digitalWrite(ledLaranja, LOW);
  digitalWrite(ledVermelho, LOW);
}
else if(temperatura >= 25 && temperatura < 30){
  digitalWrite(ledBranco, LOW);
  digitalWrite(ledLaranja, HIGH);
  digitalWrite(ledVermelho, LOW);
}
else if(temperatura <= 30){
  digitalWrite(ledBranco, LOW);
  digitalWrite(ledLaranja, LOW);
  digitalWrite(ledVermelho, HIGH);
}
//-----------------------------------------------------------------------------------------------------GPS
if (gps.encode(gpsSerial.read()))
  displayInfo();

if (millis() > 5000 && gps.charsProcessed() < 10){
  Serial.println("Sinal GPS não detectado");
}
delay(1000);
//----------------------------------------------------------------------------------------------------PH

// Leitura analógica (0–1023) → 0–5V
  int leitura = analogRead(PH_PIN);
  float volts = leitura * (5.0 / 1023.0);

  // Conversão linear aproximada (ajuste fino depois)
  // Fórmula base: pH = slope * volts + offset
  float ph = slope * volts + 21.34 + offset;

  // Impressão no Monitor Serial
  Serial.print("Tensao: ");
  Serial.print(volts, 2);
  Serial.print(" V | pH: ");
  Serial.println(ph, 2);
//----------------------------------------------------------------------------------------------TURBIDEZ

  
  int N = 200; // número de amostras

  for (int i = 0; i < N; i++) {
    volt += (analogRead(SensorTurbidez) / 1023.0) * 5.0;
  }
  volt /= N;
  volt = ArredondarPara(volt, 2);

  if (volt < 1.8) {
    NTU = 3000;
  } else if (volt > 4.2) {
    volt = 4.2;
    NTU = 0;
  } else {
    NTU = -1120.4 * pow(volt, 2) + 5742.3 * volt - 6533.8;
  }

  if (NTU < 0) NTU = 0;

  Serial.print("Turbidez ");
  Serial.print("voltagem: ");
  Serial.print(volt);
  Serial.print(" V  |  Turbidez: ");
  Serial.print(NTU);
  Serial.println(" NTU");


  //------------------------------------------------------------------------------------------------------LCD
  char linha[21];
  lcd.init();          // Inicializa o LCD
  lcd.backlight();     // Liga a iluminação
  lcd.clear();

  lcd.setCursor(0, 0);
  lcd.print("T:" + String(temperatura) + " U: " + String(umidade));
  lcd.setCursor(0, 1);
  //lcd.print("PH:" + String(pH) + "Tur:" + String(NTU));
  lcd.print("PH: 7 Tur:" + String(NTU));
  //lcd.setCursor(0, 3);
  //lcd.print("Turb:" + String(NTU) + "NTU");
  delay(1000);
//----------------------------------------------------------
double concentracao_H_mais;

concentracao_H_mais = pow(10.0, -(slope * volts + 21.34 + offset));

Serial.println(concentracao_H_mais, 20);

POH=14 - (slope * volts + 21.34 + offset);

Serial.println(POH);

concentracao_OHmenos = pow(10.0, -POH);

Serial.println(concentracao_OHmenos, 20);
//--------------------------------------------------------------------------------

if (digitalRead(pinoBoia) == LOW) {
    Serial.println("Nível de água BAIXO");
  } else {
    Serial.println("Nível de água ALTO");
  }
  delay(500);



Serial.println("---------------------------------------------------------------------------------------------------");
}


float ArredondarPara(float ValorEntrada, int CasaDecimal) {
  float multiplicador = pow(10.0f, CasaDecimal);
  return roundf(ValorEntrada * multiplicador) / multiplicador;
}



//---------------------------------------------------------------------------DISPLAYINFO GPS
void displayInfo() {
//SE A LOCALIZAÇÃO DO SINAL ENCONTRADO É VÁLIDA, ENTÃO
if (gps.location.isValid()){
  Serial.print("Latitude: ");
  Serial.println(gps.location.lat(), 6);//IMPRIME NA SERIAL O VALOR DA LATIDUE LIDA
  Serial.print("Longitude: ");
  Serial.println(gps.location.lng(), 6);//IMPRIME NA SERIAL O VALOR DA LONGITUDE LIDA
}
else {
  Serial.println("Não detectamos a localização");//SE NÃO HOUVER NENHUMA LEITURA, IMPRIME A MENSAGEM DE ERRO NA SERIAL00
}
Serial.print("Data: ");
//IMPRIME A DATA NA SERIAL
if (gps.date.isValid()){
  Serial.print(gps.date.day());//LEITURA DO DIA
  Serial.print("/");
  Serial.print(gps.date.month());//LEITURA DO MêS
  Serial.print("/");
  Serial.println(gps.date.year());//LEITURA DO ANO
}
else{
  Serial.println("Erro");//SE NÃO HOUVER NENHUMA LEITURA, IMPRIME A MENSAGEM DE ERRO NA SERIAL
} 
Serial.print("Time: "); //LEITURA DA HORA PARA SER IMPRESSA NA SERIAL
if (gps.time.isValid()){
  if (gps.time.hour() < 10)
  Serial.print(F("0")); 
  Serial.print(gps.time.hour() - 3); //AJUSTA O FUSO HORARIO PARA NOSSA REGIAO (FUSO DE SP 03:00, POR ISSO O -3 NO CÓDIGO) E IMPRIME NA SERIAL
  Serial.print(":");
  if (gps.time.minute() < 10)
  Serial.print(F("0"));
  Serial.print(gps.time.minute());//IMPRIME A INFORMAÇÃO DOS MINUTOS NA SERIAL
  Serial.print(":");
  if (gps.time.second() < 10)
  Serial.print(F("0"));
  Serial.print(gps.time.second());//IMPRIME A INFORMAÇÃO DOS SEGUNDOS NA SERIAL
}
else {
  Serial.println("Não detectamos o horário atual");//SE NÃO HOUVER NENHUMA LEITURA, IMPRIME A MENSAGEM DE ERRO NA SERIAL
}
Serial.println();
Serial.println();
delay(1000);
}
//--------------------------------------------------------------------------------------------