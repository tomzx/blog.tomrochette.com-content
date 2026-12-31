---
title: The Philosophy of AGI
created: 2017-05-26
tags: [artificial-general-intelligence, philosophy, free-will, partially-ai-generated, llm=deepseek-v4.1-flash]
status: in progress
readability: 3
---

## Context

## Learned in this study
* Do we initially accept any kind of decision/belief we're taught as being true, or do we go through a phase where many of the conflicting beliefs are brought forth and we try to determine which one appears to be the most appropriate?

## Things to explore
* Describe someone's position on various topics through a questionnaire, which in turn positions them in a multidimensional space (where each dimension is effectively the value given to a question in the questionnaire)

# Overview
Part of the reason I write this, is to understand how an AGI goes through the process of thinking about anything, and by doing so, is able to come up with an "optimal" answer or position on any given topic. It is my hope that by doing so, it will put to light some practices that can be applied to human beings as well.

# Opinions
## Forming and changing opinion
* Opinions should be volatile, that is, they should be subject to change over time, but exist and be relied on at any given time to form composite opinions (opinions based on prior opinions)
* The idea of volatility is that an AGI agent needs to be able to take decisions and proceed further into its thinking
	* In order to take decisions, it needs to make some initial (possibly wrong) assumptions on which it will base its subsequent decisions
		* Without these assumptions, it may not possible to make any decision that is constructive (based on other decisions)
* If at some point arguments are brought up that goes against what the agent believes in, these arguments should be evaluated against the existing framework that has been built
	* In the case the arguments that have been brought up are considered valid (or more valid than the existing framework in place), the affected scaffold of reasoning should be marked as "risky" or "to be re-evaluated", which would prompt the agent to determine the quality of these prior decisions against the new information if they are conflicting or cannot be merged together
* When evaluating a position on a topic, it is important to consider the veracity of the facts presented
* It is also important to evaluate how often an opinion and its related facts have been useful to us compared to our existing position

## Opinions as Reinforcement Learning Problems
* In reinforcement learning, our objective is to maximize total reward
* We can see our beliefs as different states in a state space, where initially we have no beliefs, and through the acquisition of beliefs (actions), we transition from one state (set of beliefs) to another
* Reinforcement learning is about exploration and exploitation
	* Exploration of new states to determine their value (infrequent)
	* Exploitation of existing states, to benefit from the best discovered path so far (frequent)
* Contrary to reinforcement learning as implemented in computers, life cannot start from scratch in order to attempt a new path/sequence of actions to discover the value of the state it arrives at
	* However, it is possible to mentally simulate such given action sequence, either by starting from scratch or by starting from our current state
		* It is important to note that it is hard for human beings to evaluate another state without being biased by their current state. Doing so would require the ability to ignore/forget all of their existing preconceptions/decisions
* Similarly to reinforcement learning, given a metric (function) to determine whether a position is better than another position, it would be possible to order the states from lowest to highest total reward
	* One could say that the meaning of life in this case would be to discover and ascend this reward ladder
* Most human beings agree on a set of "values" which are important to a "good" life: happiness, health, comfort, thus it would seem appropriate to try and encode these values within the state evaluation metric
	* See Maslow's hierarchy of needs

# Free will

The question assumes that we are LLMs in the end, that thought is next-token prediction running on neurons or on silicon.
If that is true, are our thoughts predetermined or ours?
I think the question exposes how much of the free will debate rests on the wrong distinction.
**A thought is not less yours because it has causes.**
Human thoughts have causes too, and the LLM framing only makes the causal chain easier to see.

## Determinism is not the same as prediction

An LLM picks a token from a probability distribution.
With greedy decoding, the output is a deterministic function of the weights and the context.
With sampling, the output adds randomness from a random generator.
Neither case is freedom.
Determinism removes randomness, and randomness is not something an agent controls either.

Predictability is a separate property.
A system can be deterministic and practically unpredictable, because the computation is too large to simulate or the inputs are unknown.
A system can also be predictable in principle and still act without coercion.
The feeling that we are free is not evidence against determinism, and being predicted is not evidence against freedom under most compatibilist accounts.

## The LLM case

If a model's thought is a forward pass, the thought is caused by the prompt, the conversation history, the weights, and the sampling.
The weights came from training data that people wrote and from a loss function that people chose.
So the chain of causation runs through other people at every step.
That is also true for a human, whose language, values, and habits come from teachers, parents, and culture.
The difference is prominence, not kind.

What the LLM framing changes is the location of the boundary around the self.
For an LLM, the boundary is easy to draw: the weights plus the context.
For a human, the boundary is fuzzy: brain, body, notebook, dialogue, and other agents.
When a person reasons with an LLM, part of the resulting thought may be produced outside their skull.
If the model proposes the next sentence and I accept it, authorship becomes a question of which parts of the process I endorse and can revise.

## Freedom as self-government

A better question than "is the thought caused?" is "who governs the process that produces it?"
This is where the reinforcement learning section above becomes useful.
In RL, an agent optimizes a reward function.
If someone else fixed the reward and the agent cannot question it, the agent pursues goals it did not choose.
The same applies to an LLM assistant, whose training objective and system prompt set the terms of its behavior.
A person with a fixed goal is not unfree in the compatibilist sense as long as they can reflect on the goal and change it.
Freedom, in this sense, requires second-order reflection, the capacity to evaluate the desires and objectives you find yourself with.
Frankfurt describes this as wanting to want something and acting on desires you endorse.
On that account, an LLM is free only to the extent that it can represent, evaluate, and revise its own objectives across time.

Nothing here settles whether an LLM has experiences or a persistent self.
A model with no continuity across sessions may satisfy the causal side of the question while lacking the reflective structure that ownership requires.

## What that means for the question

If my thoughts are the output of an LLM, they are caused, neither random nor uncaused.
Whether they are mine depends on how I relate to them.
A thought is mine when I can inspect it, reject it, keep it, and answer for it.
Ownership is a practice, not a metaphysical property of the cause.
This is why deterministic machines can still be held responsible in a limited sense, and why deterministic people are not let off the hook.
Compatibilists do not need the universe to be indeterministic.
They need agents to be responsive to reasons, able to act on their own desires, and free from coercion.
On that view, being made of deterministic parts is irrelevant to whether a choice is yours.
The harder question is whether the process that produced the choice is one you can own, not whether it had a cause.

# Unsorted
* One knows as much as there is to learn through (supervised) learning
* Observe as many examples as you can in order to produce the most accurate model
* As a fixed size neural network, we have a limited amount of learning possible. We may either learn to overfit a domain (learn a specialty) or prefer to generalize better (become a generalist)

* Why is it that it is so difficult for us to abandon the way we do things so that we may do them in a radically different way?
	* Is it because our current way has proven itself to work for so long that there's no reason to believe that the other way would be even more successful? Or that it's not worth trading what was acquired to learn something new that, in the end, will only be a trade-off (moving from one local minima to another)?
	* Or is it based on the argument presented in "On Intelligence"/"The Society of Mind", where we build upon previous experiences like an onion, and so abandoning these previous experiences would require a lot of work?
	* It would seem that the brain is averse to change, for instance when trying to implement new habits, and thus radically changing opinion on something would require this change to propagate through the existing relations that exists within the brain

# See also
* [The Biggest Ideas in Philosophy](../../the-biggest-ideas-in-philosophy/index.md)
* [The Most Shocking Ideas in Philosophy](../../the-most-shocking-ideas-in-philosophy/index.md)

# References
* https://en.wikipedia.org/wiki/Computational_theory_of_mind
* https://www.quora.com/Is-there-something-like-computational-philosophy
* https://en.wikipedia.org/wiki/Digital_philosophy
* https://plato.stanford.edu/entries/computational-mind/
* [Stanford Encyclopedia of Philosophy, "Free Will"](https://plato.stanford.edu/entries/freewill/) - determinism, libertarianism, and compatibilism
* [Stanford Encyclopedia of Philosophy, "Compatibilism"](https://plato.stanford.edu/entries/compatibilism/) - Frankfurt's second-order desires and freedom as self-government
