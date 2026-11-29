using UnityEngine;

public class ContaminacionInvisible : MonoBehaviour
{
    [Header("Visualización de Contaminación Hídrica")]
    public ParticleSystem sistemaParticulas;
    public float radioDeteccion = 12f;
    private Transform jugador;

    void Start()
    {
        if (sistemaParticulas == null)
        {
            sistemaParticulas = GetComponent<ParticleSystem>();
        }

        GameObject playerObj = GameObject.FindGameObjectWithTag("Player");
        if (playerObj != null)
        {
            jugador = playerObj.transform;
        }

        if (sistemaParticulas != null)
        {
            sistemaParticulas.Stop();
        }
    }

    void Update()
    {
        if (jugador == null || sistemaParticulas == null) return;

        float distancia = Vector3.Distance(transform.position, jugador.position);

        if (distancia <= radioDeteccion)
        {
            if (!sistemaParticulas.isPlaying)
            {
                sistemaParticulas.Play();
            }
        }
        else
        {
            if (sistemaParticulas.isPlaying)
            {
                sistemaParticulas.Stop();
            }
        }
    }
}
