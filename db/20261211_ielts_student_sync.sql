-- Her workbook saves her progress in the English Hills website database (project qfdektgfjivrqsouteuh, schema ielts).
-- Decided 11 Dec 2026, with her mother's consent. She is a minor, so:
--   * no name, email or account: the teacher makes a private link holding a random key; only its SHA-256 hash is stored;
--   * the table has row level security on and no policies or grants: nothing reads it except the functions below;
--   * her workbook calls one function with the key; the teacher's functions check ielts.is_teacher().
-- Applied with the Supabase MCP as migration "ielts_student_sync".

create table if not exists ielts.students (
  id uuid primary key default gen_random_uuid(),
  label text not null unique,                -- 'Student 1', never her name
  key_hash bytea not null unique,           -- sha256 of the key in her private link
  progress jsonb not null default '{}'::jsonb,
  progress_at timestamptz,
  created_at timestamptz not null default now()
);
alter table ielts.students enable row level security;
revoke all on ielts.students from public, anon, authenticated;

-- Teacher: make (or replace) the private link for a student. Returns the key once; the old link stops working.
create or replace function public.ielts_student_link(p_label text default 'Student 1')
returns text language plpgsql volatile security definer set search_path = '' as $$
declare k text := replace(gen_random_uuid()::text, '-', '');
begin
  if not ielts.is_teacher() then raise exception 'not allowed' using errcode = '42501'; end if;
  insert into ielts.students (label, key_hash) values (p_label, sha256(convert_to(k, 'UTF8')))
  on conflict (label) do update set key_hash = excluded.key_hash;
  return k;
end $$;

-- Teacher: every student's saved progress, for the console.
create or replace function public.ielts_student_list()
returns jsonb language plpgsql stable security definer set search_path = '' as $$
begin
  if not ielts.is_teacher() then raise exception 'not allowed' using errcode = '42501'; end if;
  return coalesce((select jsonb_object_agg(s.label, jsonb_build_object('progress', s.progress, 'at', s.progress_at, 'created', s.created_at)) from ielts.students s), '{}'::jsonb);
end $$;

-- Her workbook: with her key, save her progress (when p_data is given) and get it back, with what her teacher published
-- for her (mistakes and writing feedback, saved by the console as ielts.docs collections 'mistakes' and 'feedback').
create or replace function public.ielts_student_sync(p_key text, p_data jsonb default null)
returns jsonb language plpgsql volatile security definer set search_path = '' as $$
declare st ielts.students;
begin
  if p_key is null or length(p_key) < 32 or length(p_key) > 64 then raise exception 'not allowed' using errcode = '42501'; end if;
  select * into st from ielts.students where key_hash = sha256(convert_to(p_key, 'UTF8'));
  if not found then raise exception 'not allowed' using errcode = '42501'; end if;
  if p_data is not null then
    if jsonb_typeof(p_data) <> 'object' or octet_length(p_data::text) > 400000 then raise exception 'too big' using errcode = '22023'; end if;
    update ielts.students set progress = p_data, progress_at = now() where id = st.id returning * into st;
  end if;
  return jsonb_build_object(
    'progress', st.progress, 'at', st.progress_at,
    'mistakes', coalesce((select jsonb_agg(d.data order by d.id) from ielts.docs d where d.coll = 'mistakes'), '[]'::jsonb),
    'feedback', coalesce((select jsonb_agg(d.data order by d.id) from ielts.docs d where d.coll = 'feedback'), '[]'::jsonb));
end $$;

revoke all on function public.ielts_student_link(text), public.ielts_student_list(), public.ielts_student_sync(text, jsonb) from public, anon, authenticated;
grant execute on function public.ielts_student_link(text), public.ielts_student_list() to authenticated;
grant execute on function public.ielts_student_sync(text, jsonb) to anon, authenticated;
