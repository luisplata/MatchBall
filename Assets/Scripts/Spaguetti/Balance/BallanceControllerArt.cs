using UnityEngine;

public class BallanceControllerArt : MonoBehaviour
{
    [SerializeField] private LineRenderer lineOfBallance, lineaBase;
    [SerializeField] private Balance balance;
    [SerializeField] private Transform leftBase, rightBase;
    [SerializeField] private Transform anchorLeft, anchorRight;

    private bool _suspended;

    private void Start()
    {
        balance.AddBallanceArt(this);
    }

    /// <summary>Freezes UpdatePositions while a result beat owns the balance art (its panes and lines).</summary>
    public void SetSuspended(bool suspended)
    {
        _suspended = suspended;
    }

    // Update is called once per frame
    public void UpdatePositions()
    {
        //Scene teardown destroys this controller together with the paths; a late
        //callback must not touch path points, balls or anchors.
        if (this == null || _suspended) return;

        //Quiero que los dos puntos del linerender coinsidan con los anchorLeft y anchorRight
        //left path
        if (balance.GetLeftPath().GetLastIndexBall() < 0)
        {
            anchorLeft.position = balance.GetLeftPath().GetBasePosition().position;
        }
        else
        {
            anchorLeft.position = balance.GetLeftPath().GetLastBall().BasePosition.gameObject
                .transform.position;
        }

        //right path
        if (balance.GetRightPath().GetLastIndexBall() < 0)
        {
            anchorRight.position = balance.GetRightPath().GetBasePosition().position;
        }
        else
        {
            anchorRight.position = balance.GetRightPath().GetLastBall().BasePosition.gameObject
                .transform.position;
        }

        lineOfBallance.SetPosition(0, leftBase.position);
        lineOfBallance.SetPosition(1, rightBase.position);
        // La tira de la viga tiene el teal en V=1 y las gotas magenta hacia V=0. Unity deriva la V del
        // sentido p0->p1, así que el tablero local PvP (raíz girada 180°, p0 a la derecha en pantalla)
        // necesita el signo opuesto para seguir mostrando el borde teal arriba.
        lineOfBallance.textureScale = new Vector2(1f, rightBase.position.x < leftBase.position.x ? 1f : -1f);
        var mitad = GetCenterByTwoPoints(leftBase.position, rightBase.position);
        // Point the stem away from the play area along the board's own up axis: the second
        // board is rotated 180 degrees, so the world -Y constant used to draw into the board.
        var pointDown = mitad - transform.up * 3f;
        lineaBase.SetPosition(0, mitad);
        lineaBase.SetPosition(1, pointDown);
    }

    private Vector3 GetCenterByTwoPoints(Vector3 a, Vector3 b)
    {
        return new Vector3((a.x + b.x) / 2f, (a.y + b.y) / 2f, (a.z + b.z) / 2f);
    }
}