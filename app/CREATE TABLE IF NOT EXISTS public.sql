CREATE TABLE IF NOT EXISTS public.votes
(
    user_id integer NOT NULL,
    post_id integer NOT NULL,
    CONSTRAINT votes_pkey PRIMARY KEY (user_id, post_id),
    CONSTRAINT votes_post_id_fkey FOREIGN KEY (post_id)
        REFERENCES public."user" (id) MATCH SIMPLE
        ON UPDATE NO ACTION
        ON DELETE CASCADE,
    CONSTRAINT votes_user_id_fkey FOREIGN KEY (user_id)
        REFERENCES public."user" (id) MATCH SIMPLE
        ON UPDATE NO ACTION
        ON DELETE CASCADE
)

TABLESPACE pg_default;
-- Select all rows from 'votes'
SELECT * FROM votes;
ALTER TABLE public.votes
    OWNER to postgres;
