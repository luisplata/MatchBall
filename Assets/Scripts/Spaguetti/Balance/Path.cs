using System;
using System.Collections.Generic;
using System.Linq;
using Cysharp.Threading.Tasks;
using UnityEngine;
using UnityEngine.EventSystems;

public class Path : MonoBehaviour, IPointerClickHandler
{
    public Action OnPathClicked;
    [SerializeField] private GameObject[] pathPoints = new GameObject[36];
    [SerializeField] private Ball[] ballQueue = new Ball[36];
    [SerializeField] private PathType pathType;
    [SerializeField] private GameObject pointToTransition;
    [SerializeField] private int levelOfPath;
    [SerializeField] private int _counterBalance;
    private int _diffToMove;
    private IBalance _balance;
    private IBall _ball;
    private bool _disableControls;

    public void Configure(IBalance balance)
    {
        _balance = balance;
        _disableControls = false;
    }

    public async UniTask TryBall(Ball ball, Action callback = null)
    {
        var indexToWhile = GetNextFreeIndex();
        if (indexToWhile < 0 || indexToWhile >= ballQueue.Length)
        {
            Debug.LogWarning($"[Path] Cannot place ball: index {indexToWhile} is out of range (0..{ballQueue.Length - 1}).");
            return;
        }

        ballQueue[indexToWhile] = ball;
        ball.OnStartMove();
        await ball.MoveBall(ball.transform.position, pointToTransition.transform.position);

        //Teardown destroys the ball with the scene; never resume the move into it.
        if (this == null || ball == null) return;

        await ball.MoveBall(ball.transform.position, pathPoints[indexToWhile].transform.position, ball.ShootVfx);
        ServiceLocator.Instance.GetService<IMusicController>().PlaySfx("sfx_ball_bounce");
        callback?.Invoke();
        ball.OnFinishedMove();
    }

    public int GetBallCount()
    {
        return ballQueue.Count(ball => ball != null) + _counterBalance;
    }

    public void AddCounterBalance()
    {
        _counterBalance++;
    }

    private async UniTask MoveToAllBallsTask(int diff, bool toUp, int toStart = 0)
    {
        var listToTask = new List<UniTask>();
        if (toUp)
        {
            for (int i = ballQueue.Length - 1; i >= toStart; i--)
            {
                if (ballQueue[i])
                {
                    var ball = ballQueue[i];
                    int newIndex = i + (diff);
                    if (newIndex < ballQueue.Length)
                    {
                        listToTask.Add(ball.MoveBall(pathPoints[i].transform.position,
                            pathPoints[newIndex].transform.position));
                        ballQueue[i] = null;
                        ballQueue[newIndex] = ball;
                    }
                }
            }
        }
        else
        {
            for (int i = toStart; i < ballQueue.Length; i++)
            {
                if (ballQueue[i])
                {
                    var ball = ballQueue[i];
                    int newIndex = i - diff;
                    if (newIndex >= 0)
                    {
                        listToTask.Add(ball.MoveBall(pathPoints[i].transform.position,
                            pathPoints[newIndex].transform.position));
                        ballQueue[i] = null;
                        ballQueue[newIndex] = ball;
                    }
                }
            }
        }

        await DoSomethingWhileWaiting(listToTask, _balance.BallancesControllerArtUpdatePositions);
    }

    async UniTask DoSomethingWhileWaiting(IEnumerable<UniTask> tasks, Action callback = null)
    {
        // The owner may already be gone when a continuation resumes after teardown;
        // in that case the destroy token itself throws, so exit before touching it.
        if (this == null) return;

        var combined = UniTask.WhenAll(tasks);
        var destroyToken = this.GetCancellationTokenOnDestroy();

        while (!combined.Status.IsCompleted())
        {
            if (destroyToken.IsCancellationRequested) return;

            callback?.Invoke();
            await UniTask.Yield();
        }

        await combined;
    }


    public void RemoveCounterBalance()
    {
        _counterBalance--;
    }

    public int GetCounterBalance()
    {
        return _counterBalance;
    }

    public int GetOnlyBalls()
    {
        return ballQueue.Count(ball => ball != null);
    }

    public bool TryGetBallInPosition(int i, out Ball ball)
    {
        try
        {
            ball = ballQueue[i];
            return ball != null;
        }
        catch (Exception e)
        {
            Debug.LogError(e);
            ball = null;
            _balance.GetMediatorBalance().GameOver();
            return false;
        }
    }

    public void RemoveBall(int i)
    {
        var ball = ballQueue[i];
        if (ball.Type.Contains("_shell"))
        {
            var onlyType = ball.Type.Split('_')[0];
            ball.SetType(onlyType);
            ball.FakeRemove();
        }
        else
        {
            ball.RemoveBall();
            ballQueue[i] = null;
        }
    }

    public async UniTask MoveBallsDownByIndex(int diff, int i = 0)
    {
        await MoveToAllBallsTask(diff, false, i);
    }

    public async UniTask MoveBallsUpByIndex(int diff, int i = 0)
    {
        await MoveToAllBallsTask(diff, true, i);
    }

    public void RestartCouterBalance()
    {
        _counterBalance = 0;
    }

    public bool IsTheLastPositionFulled()
    {
        return ballQueue[^1] != null;
    }

    public void DisableControls()
    {
        _disableControls = true;
    }

    public List<Ball> GetBalls()
    {
        return ballQueue.Where(v => v).ToList();
    }

    public async UniTask DeleteColor(string colorToDelete, GameObject vfxToDestroyBalls)
    {
        for (int i = 0; i < ballQueue.Length; i++)
        {
            if (ballQueue[i] == null) continue;
            if (ballQueue[i].GetColor() == colorToDelete)
            {
                ballQueue[i].SetVfxToDestroyBalls(vfxToDestroyBalls);
                ballQueue[i].RemoveBall();
                ballQueue[i] = null;
                await MoveBallsDownByIndex(2, i);
            }
        }

        await UniTask.DelayFrame(100);
    }

    public void OnPointerClick(PointerEventData eventData)
    {
        if (_disableControls) return;
        OnPathClicked?.Invoke();
    }

    public async UniTask MoveBallsDownByIndexAsc(int diff, int index = 0)
    {
        var listToTask = new List<UniTask>();

        for (int i = index; i < ballQueue.Length; i++)
        {
            if (ballQueue[i])
            {
                var ball = ballQueue[i];
                int newIndex = i - diff;
                if (newIndex >= 0)
                {
                    listToTask.Add(ball.MoveBall(pathPoints[i].transform.position,
                        pathPoints[newIndex].transform.position));
                    ballQueue[i] = null;
                    ballQueue[newIndex] = ball;
                }
            }
        }

        await UniTask.WhenAll(listToTask);
    }

    public async UniTask MoveBallsUpByIndexAsc(int diff, int index)
    {
        var listToTask = new List<UniTask>();

        for (int i = ballQueue.Length - 1; i >= index; i--)
        {
            if (ballQueue[i])
            {
                var ball = ballQueue[i];
                int newIndex = i + (diff);
                if (newIndex < ballQueue.Length)
                {
                    listToTask.Add(ball.MoveBall(pathPoints[i].transform.position,
                        pathPoints[newIndex].transform.position));
                    ballQueue[i] = null;
                    ballQueue[newIndex] = ball;
                }
            }
        }

        await UniTask.WhenAll(listToTask);
    }


    public async UniTask MoveBallsDownByIndexDesc(int diff, int index)
    {
        var listToTask = new List<UniTask>();

        for (int i = ballQueue.Length - 1; i >= index; i--)
        {
            if (ballQueue[i])
            {
                var ball = ballQueue[i];
                int newIndex = i - diff;
                if (newIndex >= 0)
                {
                    listToTask.Add(ball.MoveBall(pathPoints[i].transform.position,
                        pathPoints[newIndex].transform.position));
                    ballQueue[i] = null;
                    ballQueue[newIndex] = ball;
                }
            }
        }

        await UniTask.WhenAll(listToTask);
    }

    public async UniTask MoveBallsUpByIndexDesc(int diff, int index)
    {
        var listToTask = new List<UniTask>();

        for (int i = ballQueue.Length - 1; i >= index; i--)
        {
            if (ballQueue[i])
            {
                var ball = ballQueue[i];
                int newIndex = i + diff;
                if (newIndex < ballQueue.Length)
                {
                    listToTask.Add(ball.MoveBall(pathPoints[i].transform.position,
                        pathPoints[newIndex].transform.position));
                    ballQueue[i] = null;
                    ballQueue[newIndex] = ball;
                }
            }
        }

        await UniTask.WhenAll(listToTask);
    }

    public void SetCounterBalance(int newCounterBalance)
    {
        _counterBalance = newCounterBalance;
    }

    public int GetLastIndexBall()
    {
        for (int i = ballQueue.Length - 1; i >= 0; i--)
        {
            if (ballQueue[i])
            {
                return i;
            }
        }

        return -1;
    }

    public Ball ExtractBall(int lastBallIndex)
    {
        var ball = ballQueue[lastBallIndex];
        ballQueue[lastBallIndex] = null;
        return ball;
    }

    public GameObject GetPointToTransition()
    {
        return pointToTransition;
    }

    public PathType GetPath()
    {
        return pathType;
    }

    public void EnableControls()
    {
        _disableControls = false;
    }

    public bool HaveSpace()
    {
        return GetNextFreeIndex() < ballQueue.Length;
    }

    /// <summary>
    /// Index where the next ball would land: the last occupied index plus two, or the
    /// authored base (level plus counter-balance) when empty. Exposed read-only so the
    /// risk policy can measure moves until the capacity loss without owning slot math.
    /// </summary>
    public int GetNextFreeIndex()
    {
        for (int i = ballQueue.Length - 1; i >= 0; i--)
        {
            if (ballQueue[i] != null)
            {
                return i + 2;
            }
        }

        return levelOfPath + _counterBalance;
    }

    public Transform GetBasePosition()
    {
        return pathPoints[levelOfPath + _counterBalance - 1].transform;
    }

    public Ball GetLastBall()
    {
        var lastIndex = GetFirstBallIndex();
        if (lastIndex < 0) return null;
        return ballQueue[lastIndex];
    }

    private int GetFirstBallIndex()
    {
        for (int i = 0; i < ballQueue.Length; i++)
        {
            if (ballQueue[i] != null)
            {
                return i;
            }
        }

        return -1;
    }

    public void RepositionBasePath()
    {
    }
}