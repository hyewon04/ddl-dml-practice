-- 오라클 LOCK 확인
SELECT s.sid,
       s.serial#,
       s.username,
       s.status,
       s.machine,
       s.program,
       o.object_name,
       l.locked_mode
  FROM v$locked_object l
  JOIN v$session s
    ON l.session_id = s.sid
  JOIN dba_objects o
    ON l.object_id = o.object_id
 WHERE o.owner = 'SCOTT'
   AND o.object_name = 'MEMBER';

-- 세션 강제 종료
ALTER SYSTEM KILL SESSION 'SID,SERIAL' immediate;
ALTER SYSTEM KILL SESSION '220,46554' immediate;