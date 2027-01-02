-- Integration test for fractional wagers. Safe to run on the hosted project:
-- all fixtures are uniquely identified and deleted before this block exits.
DO $test$
DECLARE
  v_game uuid;
  v_player uuid;
  v_gp uuid;
  v_race uuid;
  v_horse1 uuid;
  v_horse2 uuid;
  v_bet1 uuid;
  v_bet2 uuid;
  v_host_secret text := 'cents-integration-host-secret';
  v_player_token text := 'cents-integration-player-session';
  v_join_code text := 'CT' || upper(substr(replace(gen_random_uuid()::text, '-', ''), 1, 8));
  v_result jsonb;
  v_balance numeric(14,2);
  v_payout numeric(14,2);
BEGIN
  INSERT INTO public.games(game_name, join_code, host_secret_hash)
  VALUES ('Cents integration test', v_join_code, private.secret_hash(v_host_secret))
  RETURNING id INTO v_game;

  INSERT INTO public.players(game_id, display_name, player_secret_hash, active)
  VALUES (v_game, 'Cents Test Player', 'integration-test-hash', true)
  RETURNING id INTO v_player;

  INSERT INTO public.game_players(game_id, player_id, starting_credits, balance)
  VALUES (v_game, v_player, 100, 100.00)
  RETURNING id INTO v_gp;

  INSERT INTO public.races(game_id, race_number, race_name, status)
  VALUES (v_game, 1, 'Cents Test Race', 'open')
  RETURNING id INTO v_race;

  INSERT INTO public.horses(race_id, horse_number, horse_name, odds)
  VALUES (v_race, 1, 'Test Winner', 2.00)
  RETURNING id INTO v_horse1;

  INSERT INTO public.horses(race_id, horse_number, horse_name, odds)
  VALUES (v_race, 2, 'Test Other', 3.00)
  RETURNING id INTO v_horse2;

  IF NOT public.player_claim_session(v_join_code, 'Cents Test Player', v_player_token) THEN
    RAISE EXCEPTION 'TEST FAILED: player session claim';
  END IF;

  v_result := public.player_submit_bets(
    v_join_code, 'Cents Test Player', v_player_token, v_race,
    jsonb_build_array(
      jsonb_build_object('horse_id', v_horse1, 'amount', 1.25),
      jsonb_build_object('horse_id', v_horse2, 'amount', 2.50)
    )
  );
  IF (v_result->>'balance')::numeric <> 96.25 THEN
    RAISE EXCEPTION 'TEST FAILED: initial fractional submission; got %', v_result;
  END IF;

  v_result := public.player_place_bet(v_join_code, 'Cents Test Player', v_player_token, v_race, v_horse1, 1.50);
  IF (v_result->>'balance')::numeric <> 96.00 THEN
    RAISE EXCEPTION 'TEST FAILED: fractional replacement/refund; got %', v_result;
  END IF;

  SELECT id INTO v_bet2 FROM public.bets
  WHERE race_id = v_race AND game_player_id = v_gp AND horse_id = v_horse2;

  v_balance := public.player_delete_bet(v_join_code, 'Cents Test Player', v_player_token, v_bet2);
  IF v_balance <> 98.50 THEN
    RAISE EXCEPTION 'TEST FAILED: fractional deletion/refund; got %', v_balance;
  END IF;

  v_result := public.player_place_bet(v_join_code, 'Cents Test Player', v_player_token, v_race, v_horse2, 0.75);
  IF (v_result->>'balance')::numeric <> 97.75 THEN
    RAISE EXCEPTION 'TEST FAILED: fractional wager after deletion; got %', v_result;
  END IF;

  PERFORM public.host_settle_race(v_join_code, v_host_secret, v_race, v_horse1);

  SELECT balance INTO v_balance FROM public.game_players WHERE id = v_gp;
  SELECT payout INTO v_payout FROM public.bets
  WHERE race_id = v_race AND game_player_id = v_gp AND horse_id = v_horse1;

  IF v_payout <> 4.50 OR v_balance <> 102.25 THEN
    RAISE EXCEPTION 'TEST FAILED: fractional settlement/payout; payout %, balance %', v_payout, v_balance;
  END IF;

  -- Remove all test data explicitly; no production game/player records are touched.
  DELETE FROM public.credit_history WHERE game_player_id = v_gp;
  DELETE FROM public.bets WHERE race_id = v_race;
  DELETE FROM private.player_sessions WHERE game_player_id = v_gp;
  UPDATE public.races SET winning_horse_id = NULL WHERE id = v_race;
  DELETE FROM public.horses WHERE race_id = v_race;
  DELETE FROM public.races WHERE id = v_race;
  DELETE FROM public.game_players WHERE id = v_gp;
  DELETE FROM public.players WHERE id = v_player;
  DELETE FROM public.games WHERE id = v_game;

  RAISE NOTICE 'PASS: cents submission, replacement, deletion/refund, and settlement. Expected final balance $102.25.';
EXCEPTION WHEN OTHERS THEN
  -- The DO statement is atomic; any raised exception rolls back its fixture changes.
  RAISE;
END
$test$;
