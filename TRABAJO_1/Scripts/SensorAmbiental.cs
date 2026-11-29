using UnityEngine;
using TMPro;

public class SensorAmbiental : MonoBehaviour
{
    [Header("Monitoreo de Calidad de Agua - Rio Socabaya")]
    public string codigoEstacion;
    public string ubicacionDetallada;
    public float ph;
    public float oxigenoDisuelto;
    public float conductividad;
    public string evaluacionEca;

    [HideInInspector] public float cronometro = 0f;
    [HideInInspector] public bool analizando = false;
    private TextMeshProUGUI pantallaTexto;
    
    // Guarda qué estación está usando la pantalla actualmente para evitar cruces
    private static SensorAmbiental sensorActivo;

    void Start()
    {
        GameObject textObj = GameObject.Find("Texto_Pantalla");
        if (textObj != null)
        {
            pantallaTexto = textObj.GetComponent<TextMeshProUGUI>();
        }
        else
        {
            Debug.LogWarning($"[{codigoEstacion}] No se encontró el objeto 'Texto_Pantalla'.");
        }
    }

    void Update()
    {
        if (analizando && pantallaTexto != null && sensorActivo == this)
        {
            cronometro += Time.deltaTime;
            float porcentaje = Mathf.Clamp01(cronometro / 2f) * 100f;

            pantallaTexto.text = $"<b>[RECOLECTANDO MUESTRA: {codigoEstacion}]</b>\n" +
                                 $"Estabilizando electrodos: {porcentaje:F0}%";

            if (cronometro >= 2f)
            {
                analizando = false;
                cronometro = 0f;
                MostrarResultados();
            }
        }
    }

    // Se activa automáticamente al acercarte al punto de muestreo en el río
    private void OnTriggerEnter(Collider other)
    {
        if (other.CompareTag("Player"))
        {
            IniciarMedicion();
        }
    }

    // Limpia el estado al alejarte de la estación
    private void OnTriggerExit(Collider other)
    {
        if (other.CompareTag("Player") && sensorActivo == this)
        {
            analizando = false;
            cronometro = 0f;
            sensorActivo = null;
            if (pantallaTexto != null)
            {
                pantallaTexto.text = "Acércate a una estación de monitoreo (E-01, E-02, E-03) para analizar el agua.";
            }
        }
    }

    // Puedes llamarlo también desde otro script (por mirada VR o botón)
    public void IniciarMedicion()
    {
        sensorActivo = this;
        cronometro = 0f;
        analizando = true;
    }

    void MostrarResultados()
    {
        if (pantallaTexto != null)
        {
            pantallaTexto.text = $"<b>MUESTRA: {codigoEstacion}</b> ({ubicacionDetallada})\n" +
                                 $"------------------------------------\n" +
                                 $"pH: {ph:F1} (Límite ECA Cat. 3: 6.5 - 8.5)\n" +
                                 $"O.D.: {oxigenoDisuelto:F1} mg/L (Mínimo: 4.0 - 5.0)\n" +
                                 $"C.E.: {conductividad:F0} uS/cm (Aporte de sales)\n" +
                                 $"------------------------------------\n" +
                                 $"<b>EVALUACIÓN: {evaluacionEca}</b>";
        }
    }
}
