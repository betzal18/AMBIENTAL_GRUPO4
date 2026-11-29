using UnityEngine;
using UnityEngine.XR.Management;
using System.Collections;

public class ActivadorVisorVR : MonoBehaviour
{
    [Header("Configuración del Visor Cardboard")]
    public bool iniciarEnModoVR = true;
    public float distanciaInteraccion = 15f;
    public float tiempoMiradaParaActivar = 1.5f;

    private Camera camaraPrincipal;
    private float temporizadorMirada = 0f;
    private SensorAmbiental sensorMiradoActual;

    void Start()
    {
        camaraPrincipal = GetComponentInChildren<Camera>();
        if (camaraPrincipal == null) camaraPrincipal = Camera.main;

        if (iniciarEnModoVR)
        {
            StartCoroutine(IniciarSubsistemaXR());
        }
    }

    IEnumerator IniciarSubsistemaXR()
    {
        if (XRGeneralSettings.Instance != null && XRGeneralSettings.Instance.Manager != null)
        {
            yield return XRGeneralSettings.Instance.Manager.InitializeLoader();
            if (XRGeneralSettings.Instance.Manager.activeLoader != null)
            {
                XRGeneralSettings.Instance.Manager.StartSubsystems();
            }
        }
    }

    void Update()
    {
        if (camaraPrincipal == null) return;

        // Lanza un rayo invisible desde el centro de la vista del visor VR
        Ray rayoVista = new Ray(camaraPrincipal.transform.position, camaraPrincipal.transform.forward);
        RaycastHit impacto;

        if (Physics.Raycast(rayoVista, out impacto, distanciaInteraccion))
        {
            SensorAmbiental sensor = impacto.collider.GetComponent<SensorAmbiental>();

            if (sensor != null)
            {
                if (sensorMiradoActual != sensor)
                {
                    sensorMiradoActual = sensor;
                    temporizadorMirada = 0f;
                }

                temporizadorMirada += Time.deltaTime;

                // Si mantiene la mirada sobre la estación, inicia el análisis
                if (temporizadorMirada >= tiempoMiradaParaActivar && !sensor.analizando)
                {
                    sensor.analizando = true;
                    sensor.cronometro = 0f;
                    temporizadorMirada = 0f;
                }
            }
            else
            {
                ReiniciarMirada();
            }
        }
        else
        {
            ReiniciarMirada();
        }
    }

    void ReiniciarMirada()
    {
        sensorMiradoActual = null;
        temporizadorMirada = 0f;
    }

    void OnApplicationQuit()
    {
        if (XRGeneralSettings.Instance != null && XRGeneralSettings.Instance.Manager != null)
        {
            XRGeneralSettings.Instance.Manager.StopSubsystems();
            XRGeneralSettings.Instance.Manager.DeinitializeLoader();
        }
    }
}
