using UnityEngine;
using TMPro;

public class SensorAmbiental : MonoBehaviour
{
    [Header("Monitoreo de Calidad de Agua - Río Socabaya")]
    public string codigoEstacion = "EST-01";
    public string ubicacionDetallada = "Puente Socabaya";
    public float ph = 7.2f;
    public float oxigenoDisuelto = 6.5f;
    public float conductividad = 450f;
    public string evaluacionEca = "CUMPLE ECA-AGUA";

    [Header("Configuración de Interfaz (UI)")]
    [Tooltip("Arrastra aquí el objeto Texto_Pantalla desde la jerarquía")]
    public TextMeshProUGUI pantallaTexto;
    public float tiempoAnalisis = 2.0f;

    private float cronometro = 0f;
    private bool analizando = false;

    void Start()
    {
        // Si no lo asignaste manual en el Inspector, lo busca por nombre
        if (pantallaTexto == null)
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
    }

    void Update()
    {
        if (analizando && pantallaTexto != null)
        {
            cronometro += Time.deltaTime;
            
            // Mathf.Clamp01 evita que el porcentaje supere el 100%
            float porcentaje = Mathf.Clamp01(cronometro / tiempoAnalisis) * 100f;
            
            pantallaTexto.text = $"<b>[RECOLECTANDO MUESTRA: {codigoEstacion}]</b>\n" +
                                 $"Estabilizando electrodos: {porcentaje:F0}%";

            if (cronometro >= tiempoAnalisis)
            {
                analizando = false;
                MostrarResultados();
            }
        }
    }

    // Método público: puedes llamarlo desde un botón UI, Raycast VR o mirada
    public void IniciarAnalisis()
    {
        if (!analizando)
        {
            cronometro = 0f;
            analizando = true;
        }
    }

    // Se activa automáticamente cuando el jugador (Tag "Player") entra en la zona del sensor
    private void OnTriggerEnter(Collider other)
    {
        if (other.CompareTag("Player"))
        {
            IniciarAnalisis();
        }
    }

    // Limpia la pantalla cuando el jugador se aleja del punto de muestreo
    private void OnTriggerExit(Collider other)
    {
        if (other.CompareTag("Player"))
        {
            analizando = false;
            cronometro = 0f;
            if (pantallaTexto != null)
            {
                pantallaTexto.text = "Acércate a una estación de monitoreo para analizar el agua.";
            }
        }
    }

    void MostrarResultados()
    {
        if (pantallaTexto != null)
        {
            pantallaTexto.text = $"<b>MUESTRA: {codigoEstacion}</b> ({ubicacionDetallada})\n" +
                                 $"------------------------------------\n" +
                                 $"pH: {ph:F2} (Límite ECA: 6.5 - 8.5)\n" +
                                 $"O.D.: {oxigenoDisuelto:F2} mg/L (Mínimo: 5.0)\n" +
                                 $"C.E.: {conductividad:F1} uS/cm (Aporte de sales)\n" +
                                 $"------------------------------------\n" +
                                 $"<b>EVALUACIÓN: {evaluacionEca}</b>";
        }
    }
}
